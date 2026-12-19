// ESLint flat config — aislamiento de espacios (VISION 2.3, 2.6.2)
// Prohíbe imports cruzados: entre micros, micro→shell, micro→shared, shell→micro.
// La única frontera permitida shell↔micro es fetch de JSON por HTTP.
const microNames = ['ritmo-worship', 'ritmo-preaching', 'ritmo-meditation', 'ritmo-study'];

export default [
  {
    // Todos los JS de micros: nada puede salir de su carpeta
    files: ['micros/**/*.js'],
    rules: {
      'no-restricted-imports': ['error', {
        patterns: [
          {
            group: [
              '**/micros/*',            // otros micros (y también el propio, evitado más abajo si se necesita)
              'shared/**',
              '..',                      // raíz/shell
              '../..',
              '*.js',                    // imports absolutos hacia la raíz
            ],
            message: 'Micro autónomo: prohibido importar código de otros micros, de shared/ o del shell (VISION §2.3). Comunicación solo por fetch JSON.',
          },
        ],
      }],
      'no-restricted-globals': ['error',
        { name: 'require', message: 'Los micros no usan CommonJS en runtime.' },
      ],
    },
  },
  {
    // JS del shell (raíz): jamás importa código de un micro
    files: ['*.js'],
    ignores: ['micros/**'],
    rules: {
      'no-restricted-imports': ['error', {
        patterns: [
          {
            group: ['micros/**', './micros/**'],
            message: 'Shell: prohibido importar código de micros (VISION §2.6.2). Solo fetch JSON a health.json y URLs de index.json.',
          },
        ],
      }],
    },
  },
];
