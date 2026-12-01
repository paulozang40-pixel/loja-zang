import { timingSafeEqual } from 'node:crypto';
import { buscar, listar, salvar } from '../../server/pedidos.mjs';
import { json, lerCorpo, tratarErro, documentoValido } from '../../server/util.mjs';
import { adicionarAoCarrinho } from '../../server/superfrete.mjs';

function autorizado(req) {
  const senha = process.env.ADMIN_SENHA || '';
  const enviada = req.headers.get('x-senha') || '';
  if (senha.length < 8) return false;
  const a = Buffer.from(senha), b = Buffer.from(enviada);
  return a.length === b.length && timingSafeEqual(a, b);
}

const STATUS = ['aguardando_pagamento', 'em_analise', 'pago', 'enviado', 'entregue', 'cancelado', 'reembolsado'];

// Painel simples de pedidos: GET lista, POST atualiza status e rastreio.
export default async (req) => {
  if (!autorizado(req)) {
    await new Promise((r) => setTimeout(r, 600));
    return json({ erro: 'Senha incorreta.' }, 401);
  }
  try {
    if (req.method === 'GET') return json({ pedidos: await listar() });
    if (req.method === 'POST') {
      const { id, status, rastreio, enviarSuperfrete, documento } = await lerCorpo(req);
      const p = await buscar(id);
      if (!p) return json({ erro: 'Pedido não encontrado.' }, 404);
      // Manda à mão para o carrinho da SuperFrete um pedido pago que não foi sozinho
      if (enviarSuperfrete) {
        if (p.status !== 'pago') return json({ erro: 'Só pedidos pagos podem ir para a SuperFrete.' }, 400);
        if (p.superfrete) return json({ erro: 'Este pedido já está na SuperFrete.' }, 409);
        if (documento) {
          const d = String(documento).replace(/\D/g, '');
          if (!documentoValido(d)) return json({ erro: 'CPF ou CNPJ inválido. Confira os números.' }, 400);
          p.cliente.documento = d;
        }
        if (!p.cliente.documento) return json({ erro: 'Falta o CPF ou CNPJ do cliente.' }, 400);
        try { p.superfrete = await adicionarAoCarrinho(p); delete p.superfreteErro; }
        catch (e) { p.superfreteErro = e.message.slice(0, 300); await salvar(p); return json({ erro: `A SuperFrete recusou: ${p.superfreteErro}`, pedido: p }, 502); }
        await salvar(p);
        return json({ ok: true, pedido: p });
      }
      if (status) {
        if (!STATUS.includes(status)) return json({ erro: 'Status inválido.' }, 400);
        p.status = status;
        p.historico = [...(p.historico || []), { quando: new Date().toISOString(), status, por: 'painel' }];
      }
      if (typeof rastreio === 'string') p.rastreio = rastreio.trim().slice(0, 40) || null;
      await salvar(p);
      return json({ ok: true, pedido: p });
    }
    return json({ erro: 'Método não permitido.' }, 405);
  } catch (e) {
    return tratarErro(e);
  }
};

export const config = { path: '/api/admin/pedidos' };
