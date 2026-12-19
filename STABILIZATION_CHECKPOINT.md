# STABILIZATION_CHECKPOINT — `conselho100`

**Classificação:** **Baseline experimental de engenharia assistida e supervisionada**  
**Última verificação:** 2026-12-19 | **Licença:** MIT | **Visibilidade:** Privado

## Estado dos 12 Itens de Estabilização
- [x] **1. Mutante `M16_three_phase_i`:** Corrigido em `tests/test_calc_engine_v2.py` (`assertAlmostEqual(..., 123.859, places=2)`) → **20/20 mutantes mortos (`100.0%`)**.
- [x] **2. Testes numéricos precisos:** `three_phase_current`, `voltage_drop_three_phase_pct`, `shallow_foundation_terzaghi` e `pump_power_kw` com valores exatos independentes.
- [x] **3. Sensibilidade `REF-01`:** Corrigida ($d=0,42\text{ m} \Rightarrow A_s=7,34\text{ cm}^2$; $f_{ck}=25\text{ MPa} \Rightarrow A_s=6,89\text{ cm}^2, x/d=0,2741$).
- [x] **4. Empuxos e braços `REF-07`:** Sobrecarga $q_s=7,5\text{ kPa}$ ($\Delta P=10\text{ kN/m}$ em $y_2=2,00\text{ m}$) + solo ($50\text{ kN/m}$ em $y_1=1,3333\text{ m}$) $\Rightarrow y_{Pa}=1,4444\text{ m}$, $FS_{\text{tomb}}=3,554$, $e=0,2939\text{ m}$, $\sigma_{\max}=142,01\text{ kPa}$.
- [x] **5. Critérios não universais:** Notas explícitas adicionadas em `REF-01` ($x/d \le 0,45$ restrito ao Grupo I) e `REF-07` ($FS$ de referência drenada).
- [x] **6. Classificação das memórias:** Classificadas como verificações preliminares sintéticas (não dimensionamento executivo).
- [x] **7. Classificação `CASO-01`:** Reclassificado como exemplo preliminar de análise de impacto de prazo (sem rede CPM/fragnet executável anexada).
- [x] **8. Governança sincronizada:** `docs/QUALITY_GATES.md`, `docs/ENGINEERING_DEPTH_CHECKPOINT.md` e `STABILIZATION_CHECKPOINT.md` sincronizados.
- [x] **9. Conferência automatizada de memórias:** `test_automated_ref_memories_numerical_consistency` ativo em `tests/test_v21_hardening.py`.
- [x] **10. Verificação final:** `unittest` (47/47 PASS), `validate_repo.py` (PASS), `run_mutation_check.py` (20/20 PASS), `git diff --check` e `git fsck --full` aprovados.
- [x] **11. ZIP limpo:** Gerado via `git archive HEAD` (`conselho100-stabilized.zip`, sem `.git/`).
- [x] **12. Preservação:** Histórico, tags, licença MIT e visibilidade privada preservados.
