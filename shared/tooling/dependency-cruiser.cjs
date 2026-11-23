#!/usr/bin/env node
/**
 * dependency-cruiser — reglas de aislamiento entre espacios (VISION 2.3, 2.6.2)
 * Uso en CI: npx depcruise --config shared/tooling/dependency-cruiser.cjs .
 */
module.exports = {
  forbidden: [
    {
      name: 'micro-no-importa-otros-micros',
      comment: 'Un micro no puede depender de otro micro (VISION 2.3).',
      severity: 'error',
      from: { path: '^micros/([^/]+)/' },
      to: { path: '^micros/(?!$1(/|$))' },
    },
    {
      name: 'micro-no-importa-shared-ni-raiz',
      comment: 'Prohibido importar runtime de shared/ o del shell. shared/ es solo contratos + tooling de CI.',
      severity: 'error',
      from: { path: '^micros/' },
      to: { path: '^(shared/|[^/]+\\.js$)' },
    },
    {
      name: 'shell-no-importa-micros',
      comment: 'El shell jamás importa código de un micro (VISION 2.6.2). Frontera = fetch JSON.',
      severity: 'error',
      from: { path: '^(?!micros/)[^/]+\\.js$' },
      to: { path: '^micros/' },
    },
    {
      name: 'shared-tooling-solo-node',
      comment: 'El tooling de shared/ corre en CI (Node), nunca llega al navegador.',
      severity: 'warn',
      from: { path: '^shared/tooling/' },
      to: { pathNot: '^(node_modules|shared/tooling)' },
    },
  ],
};
