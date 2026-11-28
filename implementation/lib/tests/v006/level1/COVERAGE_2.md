# Pokrycie własności — testy poziomu 1, sesja 2 (runda 6)

Data: 2026-11-26. 35 własności: W-Q1–W-Q12 (`p3net-gate-quantile.md`), W-N1–W-N12 (`nashpobench2plus.md`),
W-P1–W-P11 (`domain-graph-pairs.md`, W-P8 z dopiskiem 2026-11-26). Podstawa: `v006-interfaces.md` §4–§6 i §10
(wersja 2, z punktami „Runda 2”), `v006-test-answers.md` (Q2-01–Q2-30). Testy w `test_gate_quantile.py` (G, 39), `test_nhb2plus.py`
(N, 51), `test_pairs.py` (P, 76) — razem 166 (z parametryzacjami).
Oznaczenia: brak testów z `needs_clarification` (od rundy 3); [IQ] = `iiplus_query` (pojedyncze zapytania do prawdziwego
surogatu II-Plus); [ENV] = `iiplus_env` (środowisko II-Plus bez odczytu wartości celów); **nowy** = dodany w rundzie 2;
**r3** = dodany albo zmieniony w rundzie 3; **r4** = dodany w rundzie 4; **r5** = dodany albo zmieniony w rundzie 5.

| ID | karta | test(y) |
|---|---|---|
| W-Q1 | p3net-gate-quantile.md (D-Q2, D-Q7) | G `test_W_Q1_alpha_one_passes_only_when_better_than_all_history`; w metodzie: `test_W_Q4_method_thresholds_and_decision_from_reference_predictions` |
| W-Q2 | p3net-gate-quantile.md (D-Q2) | G `test_W_Q2_better_on_one_objective_only_does_not_pass` |
| W-Q3 | p3net-gate-quantile.md (D-Q2) | G `test_W_Q3_equality_with_threshold_does_not_pass` (×4 α) |
| W-Q4 | p3net-gate-quantile.md (D-Q4; **r5**: test w metodzie na 10 × 2, b = 200, kandydat −0,5, wymagane oba wyniki bramki — I2-02) | G `test_W_Q4_threshold_is_numpy_linear_quantile_at_one_minus_alpha` (×7), `test_W_Q4_threshold_on_log_values_as_given`, `test_W_Q4_threshold_separately_per_objective`, `test_W_Q4_gate_decision_equals_per_objective_threshold_rule`, `test_W_Q4_method_thresholds_and_decision_from_reference_predictions` (×2), `test_W_Q4_test_data_discriminates_alpha_from_one_minus_alpha` (kontrola testu) |
| W-Q5 | p3net-gate-quantile.md (D-Q3, G2-D11; **r5**: 10 × 2, b = 200, ≥ 50 kroków, ≥ 5 kotwic — I2-02) | G `test_W_Q5_reference_predictions_use_candidate_anchor` (×2; runda 2: także jedno wywołanie `predict_history` z kotwicą kandydata i całą H_t, I-G1) |
| W-Q6 | p3net-gate-quantile.md (§3 krok 5; **r5**: 10 × 2, b = 200, ≥ 50 kroków, ≥ 5 faz — I2-02) | G `test_W_Q6_rejected_step_costs_nothing_and_keeps_solution` (×2) |
| W-Q7 | p3net-gate-quantile.md (D-Q5, D-Q1; **r5**: 12 × 2, b = 250, ≥ 20 przepuszczonych; odczyt z H_t na 10 × 2, b = 200 — I2-02) | G `test_W_Q7_passed_step_one_real_evaluation_and_mogomea_on_true_values`, **nowy** `test_W_Q7_passed_candidate_from_history_read_without_cost` (×2; **r3**: `real_evaluation = False` przy odczycie z H_t, `True` przy ewaluacji — Q2-23) |
| W-Q8 | p3net-gate-quantile.md (D-Q7) | G `test_W_Q8_alpha_schedule_decay_and_reset` (runda 2: także `iteration["alpha"]` po aktualizacji, I-G3; **r3**: także iteracja przerwana budżetem, Q2-29), `test_W_Q8_alpha_independent_between_runs` |
| W-Q9 | p3net-gate-quantile.md (D-Q6) | G `test_W_Q9_refit_before_prediction_iff_history_grew` (×2; runda 2: klaster kroku ∈ drzewo ostatniego `fit`, Q2-05) |
| W-Q10 | p3net-gate-quantile.md (D-Q8) | G `test_W_Q10_thousand_iterations_without_real_evaluation_stop_run`, `test_W_Q10_budget_stop_is_not_collapse` (runda 2: każde `stop` z powodem `budget`, I-G3; **r3**: `iteration` po iteracji przerwanej budżetem, Q2-29) |
| W-Q11 | p3net-gate-quantile.md (D-Q1; **r5**: `make_cell_objective`, b = 200 — mieszanie tworzy komórki niepoprawne, strażnik ≥ 1 — I2-03) | G `test_W_Q11_invalid_genotypes_never_predicted_nor_evaluated` (×2), `test_W_Q11_unchanged_or_invalid_steps_skip_gate_in_events` (×2; runda 2: pola I-G2, `valid`, wymagany ≥ 1 krok niepoprawny) |
| W-Q12 | p3net-gate-quantile.md (W17 v005) | G `test_W_Q12_accept_all_gate_matches_v005_p3netgate_history` (×2; runda 2: historia +∞ przez `predict_history`, I-G1), **nowy** `test_W_Q12_init_draws_exactly_one_getrandbits` (Q2-02) |
| W-N1 | nashpobench2plus.md (D-N1) | N `test_W_N1_domains_are_exactly_card_values`, `test_W_N1_space_matches_domains` [ENV] (**r5**: `space.n` — I2-08), `test_W_N1_out_of_grid_value_raises_value_error` (×8, indeksy — Q2-06) [ENV], `test_W_N1_out_of_grid_rejected_before_surrogate_call` [ENV] |
| W-N2 | nashpobench2plus.md (D-N1, D-N5, D-N9) | N `test_W_N2_twelve_variables_and_66_pairs`, `test_W_N2_shared_pairs_are_all_pairs_of_the_eight_nhb2_variables`, **nowy** `test_W_N2_definition_pair_is_optimizer_momentum` (I-S12), `test_W_N2_shared_names_equal_nhb2_genotype_names` |
| W-N3 | nashpobench2plus.md (D-N2, D-N6) | N `test_W_N3_f1_is_100_minus_mlp_valid_acc_epoch12` (**r6**: f1 = 100 − valid_acc, I2-11) [IQ], `test_W_N3_f1_split_is_valid` [ENV] |
| W-N4 | nashpobench2plus.md (D-N3) | N `test_W_N4_f2_is_xgboost_total_time_epoch12` [IQ] |
| W-N5 | nashpobench2plus.md (D-N4, R2-D14) | N **r5** `test_W_N5_functional_key_merges_only_adam_momentum_variants` (I-L2; **r6**: zmiana krawędzi zmienia klucz — Q2-31 (A)), `test_W_N5_adam_momentum_variants_are_three_cache_keys` [ENV], `test_W_N5_adam_momentum_variants_have_identical_objectives` [IQ] |
| W-N6 | nashpobench2plus.md (D-N4) | N `test_W_N6_momentum_reaches_surrogate_input_for_sgd_rmsprop` (×2) [ENV] |
| W-N7 | nashpobench2plus.md (U-4 (3), G2-D12 C2) | N `test_W_N7_deterministic_in_process_and_across_fresh_processes` [IQ] |
| W-N8 | nashpobench2plus.md (R3-N3) | N `test_W_N8_out_of_range_objectives_fail` (×6), `test_W_N8_in_range_objectives_pass`, `test_W_N8_range_check_reports_no_values` — sztuczny substrat |
| W-N9 | nashpobench2plus.md (D-N7) | N `test_W_N9_bridge_error_is_runtime_error`, `test_W_N9_bridge_query_equals_direct_query_in_iiplus_env` [IQ], **nowy** `test_W_N9_bridge_starts_in_init_and_close` [ENV] (I-N2), `test_W_N9_bridge_failure_raises_bridge_error` [ENV] |
| W-N10 | nashpobench2plus.md (§2.6, §6 pkt 3 popr.) | N `test_W_N10_cell_operations_match_nhb2_card`, `test_W_N10_cell_operations_match_nhb2_v005_module`, `test_W_N10_surrogate_input_cellcode_digit_is_operation_index` [ENV] |
| W-N11 | nashpobench2plus.md (D-N8) | N `test_W_N11_hv_bounds_file_matches_recorded_hash`, **nowy** `test_W_N11_load_hv_bounds_format` (I-N3), **nowy** `test_W_N11_load_hv_bounds_rejects_other_hash` (**r3**: marker zdjęty, Q2-24 (A)); część procesowa → poziom 5 (odpowiedź Q2-12) |
| W-N12 | nashpobench2plus.md (D-N7) | N `test_W_N12_verify_pinning_accepts_identical_manifest`, `test_W_N12_verify_pinning_rejects_other_model_hash` (×4), `test_W_N12_verify_pinning_rejects_other_api_commit`, **nowy** `test_W_N12_verify_pinning_rejects_missing_model_file`, **nowy** `test_W_N12_verify_pinning_rejects_extra_model_file`, `test_W_N12_manifest_pins_card_commit_and_model_hashes` [ENV] (runda 2: pliki epoki 200; wagi warunkowe dopuszczone, nie wymagane — Q2-27 (B)) |
| W-P1 | domain-graph-pairs.md (§2) | P `test_W_P1_pair_count_is_n_choose_2` (×5) |
| W-P2 | domain-graph-pairs.md (§4) | P `test_W_P2_pairs_follow_genotype_coordinate_order` (×5; runda 2: dokładny układ para po parze, Q2-15 (d)), `test_W_P2_names_equal_genotype_coordinates_iiplus_and_fcnet`, `test_W_P2_order_independent_of_hash_seed` |
| W-P3 | domain-graph-pairs.md (§4) | P `test_W_P3_pair_list_opens_no_table_or_surrogate` |
| W-P4 | domain-graph-pairs.md (§4, R3-N6, D-N9) | P `test_W_P4_iiplus_single_definition_edge_momentum_optimizer` (runda 2: `DEFINITION_PAIR`), `test_W_P4_iiplus_28_pairs_marked_shared_with_nhb2` |
| W-P5 | domain-graph-pairs.md (§3, G1-T6) | P `test_W_P5_target_rows_have_empty_measurement_columns` (runda 2: `edge_in_base`, `None`, kopia — Q2-16) |
| W-P6 | domain-graph-pairs.md (§3, G2-D8) | P `test_W_P6_assessment_follows_g2_d8` (×15; runda 2: N = None → brak źródła, Q2-17) |
| W-P7 | domain-graph-pairs.md (G2-D5) | P `test_W_P7_kappa_known_values`, `test_W_P7_kappa_matches_sklearn_and_is_symmetric`, **nowy** `test_W_P7_kappa_unequal_lengths_raise`, **nowy** `test_W_P7_kappa_single_category_full_agreement_is_one`, `test_W_P7_kappa_depends_only_on_pre_discussion_codings` |
| W-P8 | domain-graph-pairs.md (G2-D14; dopisek 2026-11-26) | P `test_W_P8_votes_counted_per_paper_not_per_claim`, `test_W_P8_one_paper_with_two_claim_types_is_one_vote`, `test_W_P8_majority_with_conflict_flag`, **nowy** `test_W_P8_flag_papers_lists_opposing_papers` (**r3**: marker zdjęty, Q2-26 (A)), **nowy** `test_W_P8_no_conflict_flag_is_none_and_flag_papers_empty`, **nowy** `test_W_P8_tie_sets_flag` (**r3**: `flag_papers` = wszystkie głosujące), **nowy** `test_W_P8_paper_votes_its_prevailing_state`, **nowy** `test_W_P8_paper_with_internal_tie_abstains`, **nowy** `test_W_P8_abstaining_paper_does_not_break_tie` (**r3**: flaga „1 z 2”, `flag_papers`, Q2-25/Q2-26), **nowy** `test_W_P8_unclear_only_paper_does_not_vote`, **nowy** `test_W_P8_mixed_dependent_majority_label`, **r3** `test_W_P8_mixed_type_paper_typed_by_claim_majority` (Q2-28 (B)), **r4** `test_W_P8_paper_type_counts_only_its_dependent_claims` (Q2-30 (A)), `test_W_P8_unanimous_papers_no_conflict_flag` (×2), `test_W_P8_analytic_majority_gives_dependent` |
| W-P9 | domain-graph-pairs.md (G2-D14, G2-D5) | P `test_W_P9_tie_gives_no_source_never_independent` (×3), `test_W_P9_no_papers_gives_no_source`; także `test_W_P8_tie_sets_flag`, `test_W_P8_abstaining_paper_does_not_break_tie` |
| W-P10 | domain-graph-pairs.md (G2-D14) | P `test_W_P10_r6_claims_do_not_change_state` (runda 2: R-6 poza `papers`), `test_W_P10_r6_claim_does_not_break_tie` |
| W-P11 | domain-graph-pairs.md (G2-D8, G2-D14) | P `test_W_P11_claim_rule_state` (×12), `test_W_P11_llm_only_papers_count_and_state_without_llm`, **nowy** `test_W_P11_paper_is_llm_only_only_if_all_claims_llm` (Q2-18 (f)), `test_W_P11_state_without_llm_equals_aggregation_without_llm_papers` (×4) |

## Uwagi

- Wszystkie 35 własności mają testy. W-N11: część procesowa przeniesiona na poziom 5 (odpowiedź Q2-12).
- Otwarte pytania: brak (Q2-31 rozstrzygnięte w rundzie 6: (A)).
- Markery (Q2-22): `iiplus_query` i `iiplus_env` — brak środowiska II-Plus daje błąd, nie pominięcie; `nb201_data`
  (sesja 1) — pominięcie bez danych NB201. Dawny `benchmark_data` usunięty z `conftest.py` (żaden test sesji 1 go
  nie używał).
- Wyciek: testy [IQ] porównują wartości w pamięci, niepowodzenie bez liczb (`pytest.fail(..., pytrace=False)`);
  nie uruchamiać z `-l`. W-N8 i W-N10 nie czytają wartości celów; `test_W_N11_load_hv_bounds_format` raportuje
  granice f2 bez liczb.
- Stan: wszystkie testy padają (brak `p3net.v006`); sprawdzono tylko zbieranie (`--collect-only`: 166 testów,
  bez ostrzeżeń).

## Potwierdzenie (runda 4, 2026-11-26)

- (a) Markery `needs_clarification` w plikach sesji 2: 0 (`test_gate_quantile.py`, `test_nhb2plus.py`, `test_pairs.py`).
- (b) Każda własność W-Q1–W-Q12, W-N1–W-N12, W-P1–W-P11 ma co najmniej jeden test o nazwie `test_W_<ID>_…`
  (sprawdzone skryptem po nazwach; tabela wyżej).
- (c) `pytest --collect-only` dla trzech plików sesji 2: 165 testów, 0 błędów, 0 ostrzeżeń; `ruff check` (bez E501):
  bez uwag.

## Stan po rundzie 5 (2026-11-27, implementacja G4-1 istnieje; kodu nie czytano)

- `test_gate_quantile.py`: 39/39 zielonych, czas pliku ~9 s (pomiar `pytest -q`).
- `test_nhb2plus.py`: `test_W_N5_functional_key_…` czerwony — brak `nhb2plus.functional_key` (nowy punkt I-L2);
  testy [ENV]/[IQ] czerwone na tej maszynie przez środowisko II-Plus (most: brak plików modeli), nie przez testy.
