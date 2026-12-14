# Relatório de Auditoria com Arquivo Local

- **Data/Hora de Criação do Arquivo:** `14/12/2026 às 17:41:37`

- **Caminho do Arquivo:** `arquivos/restosapagar-2024.csv`
- **Total de Linhas Auditadas:** `346`
- **Total de Colunas:** `15`

---

## 🛠️ Conferência de Erros na Estrutura do Arquivo

> ✅ **Nenhum erro estrutural detectado.** A consistência das colunas foi mantida em todos os blocos do arquivo.

---

## 📋 Qualidade e Estatísticas das Colunas

1. `Ano` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **1** 🟢 [Enum] | 📊 **Numérica:** [Mín: 2024.0, Máx: 2024.0, Média: 2024.0, DesvPad: 0.0]
2. `CodigoDetalhamentoFonte` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **28** 🟢 [Enum] | 📊 **Numérica:** [Mín: 500.0, Máx: 759.050902, Média: 571.12, DesvPad: 105.31]
3. `CodigoElemento` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **38** 🟢 [Enum] | 📊 **Numérica:** [Mín: 319003.0, Máx: 449092.0, Média: 367812.19, DesvPad: 50982.37]
4. `CodigoPoder` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **4** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 5.0, Média: 4.64, DesvPad: 0.95]
5. `CodigoUnidadeGestora` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **54** ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 10101.0, Máx: 800102.0, Média: 343890.68, DesvPad: 147433.79]
6. `CpfCnpjNis` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **260** ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 6, Tam Máx: 14, Média: 13.21]
7. `DetalhamentoFonte` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
8. `Elemento` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **32** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 8, Tam Máx: 120, Média: 32.31]
9. `Favorecido` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **259** ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 10, Tam Máx: 77, Média: 35.45]
10. `Id` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **346** ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 121.0, Máx: 9794.0, Média: 4887.16, DesvPad: 2683.81]
11. `Poder` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **4** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 15, Tam Máx: 18, Média: 15.21]
12. `UnidadeGestora` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **54** ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 3, Tam Máx: 23, Média: 5.77]
13. `ValorNaoProcessado` ➔ Nulos: **0.0%** | Zeros: **69.08%** | Distintos: **107** ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 0.0, Máx: 1894978.86, Média: 56923.65, DesvPad: 224907.74]
14. `ValorNaoProcessadoLiquidado` ➔ Nulos: **0.0%** | Zeros: **99.42%** | Distintos: **3** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 0.0, Máx: 29890.93, Média: 94.87, DesvPad: 1611.88]
15. `ValorProcessado` ➔ Nulos: **0.0%** | Zeros: **60.69%** | Distintos: **119** ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 0.0, Máx: 1679599.15, Média: 22275.89, DesvPad: 130666.05]