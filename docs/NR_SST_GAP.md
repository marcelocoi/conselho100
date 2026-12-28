# Matriz de Cobertura e Travas Legais — NRs de Segurança do Trabalho (`conselho100`)

**Data da auditoria:** 2026-12-27 | **Branch:** `feat/v2.2-abnt-nr-contracts-ux` | **Fase:** Fase 2  
**Escopo:** Mapeamento das 16 Normas Regulamentadoras (NRs) do Ministério do Trabalho e Emprego (MTE) críticas para construção civil, obras e instalações industriais, com critérios de **trava legal** (obrigação cogente — nunca flexibilizar por "reengenharia" ou redução de custo).

---

## Resumo Executivo do Gap Analysis (SST / NRs)

| Indicador | Antes da Fase 2 | Após a Fase 2 |
|---|---|---|
| NRs individualizadas no `normative-register.csv` | 1 linha agrupada (`NR-01/10/12/13/18/35`) | **16 NRs individualizadas (obrigação legal `N1`)** |
| Cobertura de roteamento (`router.py`) | 4 NRs (`NR-10`, `NR-12`, `NR-18`, `NR-35`) | **16 NRs + termos de campo (`PGR`, `GRO`, `EPI`, `PCMSO`, `espaço confinado`, `andaime`, `linha de vida`)** |
| Travas de Paralisação (Risco Grave e Iminente) | Genérico | **Explicitadas por NR para acionamento automático em `#91` e `#99`** |

---

## Matriz Completa das 16 NRs Críticas em Obras

| NR | Título / Objeto | Natureza | Gatilho de Risco Grave / Trava Legal | Módulos `conselho100` |
|---|---|---|---|---|
| **NR-01** | Disposições Gerais e Gerenciamento de Riscos Ocupacionais (GRO/PGR) | Obrigação legal | Ausência de PGR atualizado ou inventário de riscos antes de iniciar frente de serviço | `M26`, `M01` |
| **NR-06** | Equipamento de Proteção Individual (EPI) | Obrigação legal | Trabalho exposto sem EPI adequado com CA válido e registro de entrega/treinamento | `M26` |
| **NR-07** | Programa de Controle Médico de Saúde Ocupacional (PCMSO) | Obrigação legal | Trabalhador em função crítica (altura, elétrica, espaço confinado) sem ASO apto | `M26` |
| **NR-09** | Avaliação e Controle das Exposições Ocupacionais (Físicos, Químicos, Biológicos) | Obrigação legal | Exposição a ruído, sílica/poeira mineral ou agentes químicos sem monitoramento/controle | `M26`, `M27` |
| **NR-10** | Segurança em Instalações e Serviços em Eletricidade | Obrigação legal | Intervenção energizada sem desenergização/bloqueio (LOTO), prontuário ou capacitação | `M26`, `M18` |
| **NR-11** | Transporte, Movimentação, Armazenagem e Manuseio de Materiais | Obrigação legal | Içamento/guindaste/empilhadeira sem plano de rigging, inspeção ou operador habilitado | `M26`, `M14` |
| **NR-12** | Segurança no Trabalho em Máquinas e Equipamentos | Obrigação legal | Serra circular, betoneira ou equipamento sem proteção fixa/intertravamento e parada de emergência | `M26`, `M21` |
| **NR-13** | Caldeiras, Vasos de Pressão, Tubulações e Tanques Metálicos | Obrigação legal | Operação de vaso de pressão/compressor sem prontuário, válvula de segurança ou inspeção vigente | `M26`, `M21` |
| **NR-15** | Atividades e Operações Insalubres | Obrigação legal | Exposição acima dos limites de tolerância sem neutralização ou laudo técnico (LTCAT) | `M26`, `M02` |
| **NR-16** | Atividades e Operações Perigosas | Obrigação legal | Operação com inflamáveis, explosivos ou energia elétrica sem delimitação de área de risco e laudo | `M26`, `M02` |
| **NR-18** | Segurança e Saúde no Trabalho na Indústria da Construção | Obrigação legal | Escavação > 1,25 m sem escoramento, andaime irregular, ausência de **PGR da obra** (que substituiu o antigo PCMAT; exige profissional legalmente habilitado em SST, admitindo técnico de segurança apenas para obras até 7 m de altura e máximo de 10 trabalhadores) ou ausência de EPC | `M26`, `M08`, `M09` |
| **NR-23** | Proteção Contra Incêndios | Obrigação legal | Canteiro/edificação sem rotas de fuga desobstruídas, extintores válidos ou plano de emergência | `M26`, `M19` |
| **NR-24** | Condições Sanitárias e de Conforto nos Locais de Trabalho | Obrigação legal | Áreas de vivência, sanitários, vestiários ou refeitório fora do padrão mínimo legal | `M26` |
| **NR-26** | Sinalização de Segurança | Obrigação legal | Ausência de sinalização de risco, isolamento de área e FISPQ/FDS de produtos químicos | `M26`, `M25` |
| **NR-33** | Segurança e Saúde nos Trabalhos em Espaços Confinados | Obrigação legal | Entrada em galeria, reservatório ou poço sem PET, vigia, monitoramento de atmosfera e equipe de resgate | `M26`, `M17`, `M24` |
| **NR-35** | Trabalho em Altura | Obrigação legal | Trabalho acima de 2,00 m sem Análise de Risco (AR), linha de vida/ancoragem certificada, cinto paraquedista ou ASO | `M26`, `M14`, `M16` |

---

## Regra Inegociável do Conselho (`#91` e `#99`)
- A segurança de pessoas **sempre prevalece** sobre prazo, custo ou documentação incompleta.
- Nenhuma proposta de economia ("engenharia de valor") pode suprimir EPC, EPI, escoramento, linha de vida, PET ou bloqueio elétrico exigido por NR.
