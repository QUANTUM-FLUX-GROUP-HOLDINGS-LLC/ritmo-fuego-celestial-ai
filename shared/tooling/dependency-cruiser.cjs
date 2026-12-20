#!/usr/bin/env node
/**
 * dependency-cruiser — reglas de aislamiento entre espacios (VISION 2.3, 2.6.2)
 * Uso en CI: npx depcruise --config shared/tooling/dependency-cruiser.cjs --output-type err .
 * S109: node_modules no se sigue (doNotFollow) — el grafo es el del repo, no el de las devDeps;
 * y la regla shared-tooling-solo-node ignora los módulos core de Node (fs, path…), que son
 * el único runtime legítimo del tooling de CI.
 */
module.exports = {
  options: {
    doNotFollow: { path: 'node_modules' },
    exclude: { path: 'node_modules' },
  },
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
      comment: 'El tooling de shared/ corre en CI (Node), nunca llega al navegador. Los core de Node son su runtime legítimo.',
      severity: 'warn',
      from: { path: '^shared/tooling/' },
      to: { pathNot: '^(node_modules|shared/tooling)', dependencyTypesNot: ['core'] },
    },
  ],
};
