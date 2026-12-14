# Relatório de Auditoria com Arquivo Local

- **Data/Hora de Criação do Arquivo:** `14/12/2026 às 17:41:39`

- **Caminho do Arquivo:** `arquivos/despesas-2025.csv`
- **Total de Linhas Auditadas:** `1456562`
- **Total de Colunas:** `71`

---

## 🛠️ Conferência de Erros na Estrutura do Arquivo

> ✅ **Nenhum erro estrutural detectado.** A consistência das colunas foi mantida em todos os blocos do arquivo.

---

## 📋 Qualidade e Estatísticas das Colunas

1. `Acao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **324** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 13, Tam Máx: 178, Média: 52.14]
2. `AgenciaOrigem` ➔ Nulos: **70.47%** | Zeros: **0.0%** | Distintos: **10** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 104.0, Máx: 3665.0, Média: 853.82, DesvPad: 817.3]
3. `Ano` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **1** 🟢 [Enum] | 📊 **Numérica:** [Mín: 2025.0, Máx: 2025.0, Média: 2025.0, DesvPad: 0.0]
4. `AnoLicitacao` ➔ Nulos: **0.0%** | Zeros: **72.36%** | Distintos: **34** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 0.0, Máx: 2025.0, Média: 557.65, DesvPad: 904.08]
5. `BancoOrigem` ➔ Nulos: **70.47%** | Zeros: **0.0%** | Distintos: **3** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 1.0, Máx: 104.0, Média: 19.65, DesvPad: 6.46]
6. `CargoFuncao` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
7. `CategoriaEconomica` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **2** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 18, Tam Máx: 19, Média: 18.04]
8. `CodigoAcao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **334** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 3.0, Máx: 8683.0, Média: 2241.04, DesvPad: 891.73]
9. `CodigoCategoriaEconomica` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **2** 🟢 [Enum] | 📊 **Numérica:** [Mín: 3.0, Máx: 4.0, Média: 3.04, DesvPad: 0.2]
10. `CodigoConvenioConcedido` ➔ Nulos: **0.0%** | Zeros: **99.03%** | Distintos: **1085** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 0.0, Máx: 250770.0, Média: 2069.57, DesvPad: 22025.76]
11. `CodigoConvenioRecebido` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
12. `CodigoDetalhamentoFonte` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **221** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 500.0, Máx: 899.000113, Média: 535.7, DesvPad: 82.98]
13. `CodigoElementoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **55** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 1.0, Máx: 96.0, Média: 34.08, DesvPad: 22.64]
14. `CodigoFonte` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **55** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 500.0, Máx: 899.0, Média: 535.66, DesvPad: 82.99]
15. `CodigoFuncao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **24** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 28.0, Média: 10.51, DesvPad: 6.3]
16. `CodigoFuncionalProgramatica` ➔ Nulos: **0.0%** | Zeros: **100.0%** | Distintos: **1** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 0.0, Máx: 0.0, Média: 0.0, DesvPad: 0.0]
17. `CodigoGestaoEmitente` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **60** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 1.0, Máx: 60201.0, Média: 21860.59, DesvPad: 21962.64]
18. `CodigoGrupoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **6** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 6.0, Média: 2.77, DesvPad: 0.74]
19. `CodigoModalidade` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **13** 🟢 [Enum] | 📊 **Numérica:** [Mín: 40.0, Máx: 92.0, Média: 88.87, DesvPad: 7.15]
20. `CodigoOrgao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **30** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 80.0, Média: 36.51, DesvPad: 15.35]
21. `CodigoPlanoOrcamentario` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
22. `CodigoProcesso` ➔ Nulos: **0.01%** | Zeros: **0.01%** | Distintos: **40216** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 2, Tam Máx: 15, Média: 10.57]
23. `CodigoPrograma` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **58** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 2.0, Máx: 1000.0, Média: 154.05, DesvPad: 244.67]
24. `CodigoSubFuncao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **74** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 31.0, Máx: 846.0, Média: 242.91, DesvPad: 168.55]
25. `CodigoSubelementoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **885** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 1721.0, Máx: 5852.0, Média: 3162.39, DesvPad: 1072.36]
26. `CodigoSubtitulo` ➔ Nulos: **0.0%** | Zeros: **81.96%** | Distintos: **11** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] | 📊 **Numérica:** [Mín: 0.0, Máx: 59.0, Média: 9.71, DesvPad: 20.52]
27. `CodigoUnidadeGestora` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **118** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 10101.0, Máx: 800102.0, Média: 363743.31, DesvPad: 153588.47]
28. `Contrato` ➔ Nulos: **0.0%** | Zeros: **71.08%** | Distintos: **10066** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 0.0, Máx: 25005680.0, Média: 6442633.94, DesvPad: 10350099.58]
29. `CpfCnpjNis` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **13968** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 6, Tam Máx: 14, Média: 12.84]
30. `CredorRetencao` ➔ Nulos: **89.83%** | Zeros: **0.0%** | Distintos: **1338** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 191.0, Máx: 92892256000179.0, Média: 14237550584568.4, DesvPad: 17639642510979.47]
31. `Data` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **338** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 19, Tam Máx: 19, Média: 19.0]
32. `DescricaoElementoDespesa` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
33. `DescricaoEsfera` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
34. `DescricaoIdUso` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **2** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 30, Tam Máx: 33, Média: 30.18]
35. `DetalhamentoFonte` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **207** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 12, Tam Máx: 185, Média: 55.92]
36. `Documento` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **40255** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 11, Tam Máx: 11, Média: 11.0]
37. `DocumentoEmpenho` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **11374** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 11, Tam Máx: 11, Média: 11.0]
38. `DomicilioBancarioOrigem` ➔ Nulos: **70.47%** | Zeros: **0.0%** | Distintos: **449** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 6, Tam Máx: 10, Média: 8.29]
39. `ElementoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **55** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 8, Tam Máx: 120, Média: 31.91]
40. `Embasamento` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **6242** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 8, Tam Máx: 223, Média: 48.45]
41. `Emenda` ➔ Nulos: **99.66%** | Zeros: **0.0%** | Distintos: **969** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 12, Tam Máx: 12, Média: 12.0]
42. `Esfera` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **2** 🟢 [Enum] | 📊 **Numérica:** [Mín: 10.0, Máx: 20.0, Média: 13.06, DesvPad: 4.61]
43. `Favorecido` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **14319** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 7, Tam Máx: 104, Média: 33.44]
44. `Fonte` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **55** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 26, Tam Máx: 141, Média: 41.42]
45. `Funcao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **24** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 5, Tam Máx: 21, Média: 12.17]
46. `GrupoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **6** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 13, Tam Máx: 26, Média: 24.62]
47. `HistoricoDocumento` ➔ Nulos: **20.09%** | Zeros: **0.0%** | Distintos: **66976** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 4, Tam Máx: 1023, Média: 231.89]
48. `Id` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **100000** ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 393596660.0, Máx: 394997659.0, Média: 394297159.5, DesvPad: 432049.48]
49. `IdFavorecido` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **14359** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 8314695.0, Máx: 8426492.0, Média: 8374489.52, DesvPad: 33173.44]
50. `IdUso` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **2** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 2.0, Média: 1.06, DesvPad: 0.24]
51. `Modalidade` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **13** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 18, Tam Máx: 129, Média: 20.89]
52. `NomeCredorRetencao` ➔ Nulos: **89.83%** | Zeros: **0.0%** | Distintos: **1334** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 3, Tam Máx: 97, Média: 30.82]
53. `NomeTipoRetencao` ➔ Nulos: **89.83%** | Zeros: **0.0%** | Distintos: **133** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 15, Tam Máx: 100, Média: 37.48]
54. `NumeroLicitacao` ➔ Nulos: **0.0%** | Zeros: **78.31%** | Distintos: **2810** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 1, Tam Máx: 15, Média: 4.15]
55. `NumeroProcesso` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
56. `Orgao` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
57. `PlanoOrcamentario` ➔ Nulos: **100.0%** | Zeros: **0.0%** | Distintos: **0** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros]
58. `Processo` ➔ Nulos: **99.03%** | Zeros: **0.0%** | Distintos: **201** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 13, Tam Máx: 238, Média: 141.38]
59. `ProcessoAssunto` ➔ Nulos: **99.03%** | Zeros: **0.0%** | Distintos: **94** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 3, Tam Máx: 42, Média: 17.75]
60. `Programa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **58** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 7, Tam Máx: 111, Média: 31.2]
61. `SubFuncao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **74** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 7, Tam Máx: 48, Média: 23.71]
62. `SubelementoDespesa` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **852** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 5, Tam Máx: 141, Média: 44.28]
63. `Subtitulo` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **11** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 6, Tam Máx: 16, Média: 7.0]
64. `TipoFavorecido` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **4** 🟢 [Enum] | 📊 **Numérica:** [Mín: 1.0, Máx: 4.0, Média: 1.79, DesvPad: 0.68]
65. `TipoLicitacao` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **17** 🟢 [Enum] | 📝 **Texto:** [Tam Mín: 6, Tam Máx: 70, Média: 22.76]
66. `TipoRetencao` ➔ Nulos: **89.83%** | Zeros: **0.0%** | Distintos: **133** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: 1.0, Máx: 387.0, Média: 81.9, DesvPad: 84.73]
67. `UnidadeGestora` ➔ Nulos: **0.0%** | Zeros: **0.0%** | Distintos: **118** 🟢 [Enum] ⚠️ [Caso 2: >50 Distintos] | 📝 **Texto:** [Tam Mín: 16, Tam Máx: 90, Média: 42.15]
68. `ValorEmpenho` ➔ Nulos: **0.0%** | Zeros: **87.85%** | Distintos: **11750** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: -11999970.75, Máx: 60197767.2, Média: 17727.38, DesvPad: 642778.99]
69. `ValorLiquidado` ➔ Nulos: **0.0%** | Zeros: **43.23%** | Distintos: **31515** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: -14090938.51, Máx: 174767291.3, Média: 36665.47, DesvPad: 1795974.02]
70. `ValorPago` ➔ Nulos: **0.0%** | Zeros: **71.06%** | Distintos: **18777** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: -12727145.73, Máx: 11451377.97, Média: 14010.9, DesvPad: 265185.54]
71. `ValorRap` ➔ Nulos: **0.0%** | Zeros: **97.85%** | Distintos: **11464** 🟢 [Enum] ⚠️ [Caso 1: >50 Nulos/Zeros] ⚠️ [Caso 2: >50 Distintos] | 📊 **Numérica:** [Mín: -303947.44, Máx: 2724191.27, Média: 1024.39, DesvPad: 31310.34]

---

> **⚠️ Aviso: Colunas com exatamente as mesmas estatísticas de dados (possíveis colunas duplicadas com nomes diferentes):**

> - `CargoFuncao`, `CodigoConvenioRecebido`, `CodigoPlanoOrcamentario`, `DescricaoElementoDespesa`, `DescricaoEsfera`, `NumeroProcesso`, `Orgao`, `PlanoOrcamentario`
