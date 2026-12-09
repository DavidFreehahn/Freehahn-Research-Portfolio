# Verification record

Every step of the certificate workflow ([`.github/workflows/verify.yml`](../.github/workflows/verify.yml)) was re-run on 9 December 2026 as recorded runs in Claude Science, outside GitHub Actions, on commit `463a646` (`main`). Each step ran exactly as the workflow runs it, from the repository root; its full output is kept in [`verification/`](verification/).

**Result: 44 of 44 steps pass**: the 40 programs in `scripts/` (the 39 certificates and the claims index), the two independent cross-checks in `research/brocard/`, and the two Atlas test suites,, 27 minutes of computing in all.

| | |
|---|---|
| Python | 3.13.18 (the workflow uses 3.12) |
| Platform | Linux-6.18.44-fc-v1422-x86_64 |
| Packages | standard library for every certificate; SymPy 1.14.0 and mpmath 1.3.0 with NumPy for the two cross-checks, as the workflow pins them; NumPy and Pillow for the Atlas image tests |
| How | two runs in parallel, alternating the workflow's steps; the `pip install` lines were replaced by installing the same versions into the run's environment |

This re-run is a second, independent execution of the same programs, not a second proof: a mistake shared by a program and the statement it checks would pass both times. The figures on the landing page add a different kind of check: each recomputes the numbers it draws by a route separate from the certificate and asserts them against the record ([`figures/`](../figures/)).

In the two Atlas logs, the temporary folder named in two expected error messages is written `$TMPDIR`; nothing else in the logs was changed.

| Step | What it checks | Command | Result | Time | Output |
|---|---|---|---|---|---|
| 1 | Claims index (documents and certificates in step) | `python3 scripts/claims_index.py` | pass | 0 s | [log](verification/01_Claims_index_documents_and_certificates_in_step.txt) |
| 2 | PARI census twin (Appendix P) | `python3 scripts/verify_pari.py` | pass | 0 s | [log](verification/02_PARI_census_twin_Appendix_P.txt) |
| 3 | Atlas tests (tools/atlas) | `python3 tools/atlas/tests/test_atlas.py` | pass | 5 s | [log](verification/03_Atlas_tests_tools_atlas.txt) |
| 4 | Atlas image tests (tools/atlas) | `python3 tools/atlas/tests/test_atlas_image.py` | pass | 14 s | [log](verification/04_Atlas_image_tests_tools_atlas.txt) |
| 5 | Canonical definitions (baseline) | `python3 scripts/framework_defs.py` | pass | 0 s | [log](verification/05_Canonical_definitions_baseline.txt) |
| 6 | Master 11 theorems | `python3 scripts/master11_checks.py` | pass | 0 s | [log](verification/06_Master_11_theorems.txt) |
| 7 | Supplement 26 (log2 3 exact, Rabinowitsch, 1001) | `python3 scripts/supp26_checks.py` | pass | 2 s | [log](verification/07_Supplement_26_log2_3_exact_Rabinowitsch_1001.txt) |
| 8 | Same bar gives E8^3, opposite bars give Leech (26.8) | `python3 scripts/octoleech_bars.py` | pass | 49 s | [log](verification/08_Same_bar_gives_E8_3_opposite_bars_give_Leech_26_8.txt) |
| 9 | Code-to-lattice map, length 3 (Supplement 27) | `python3 scripts/octoleech_tensor.py` | pass | 73 s | [log](verification/09_Code_to_lattice_map_length_3_Supplement_27.txt) |
| 10 | Wilson s in the Hentschel-Nebe classification (Supplement 28) | `python3 scripts/nebe72_counts.py` | pass | 100 s | [log](verification/10_Wilson_s_in_the_Hentschel_Nebe_classification_Supplement_28.txt) |
| 11 | Nebe extremal 72 from Wilson octonions (Supplement 29) | `python3 scripts/nebe72_extremal.py` | pass | 69 s | [log](verification/11_Nebe_extremal_72_from_Wilson_octonions_Supplement_29.txt) |
| 12 | Left and right multiplication by s (Supplement 36) | `python3 scripts/left_right_split.py` | pass | 21 s | [log](verification/12_Left_and_right_multiplication_by_s_Supplement_36.txt) |
| 13 | From s to the Monster (Supplement 37) | `python3 scripts/s_to_monster.py` | pass | 12 s | [log](verification/13_From_s_to_the_Monster_Supplement_37.txt) |
| 14 | The Galois twist and (A7 x L2(7)):2 (Supplement 38) | `python3 scripts/s_twist.py` | pass | 36 s | [log](verification/14_The_Galois_twist_and_A7_x_L2_7_2_Supplement_38.txt) |
| 15 | (A7 x L2(7)):2 is the Co1 maximal subgroup; the twist of Lambda' (Supplement 39) | `python3 scripts/co1_maximal.py` | pass | 71 s | [log](verification/15_A7_x_L2_7_2_is_the_Co1_maximal_subgroup_the_twist_of_Lambda_.txt) |
| 16 | Lab observations 37.8 certified (Supplement 39) | `python3 scripts/lab_certify.py` | pass | 34 s | [log](verification/16_Lab_observations_37_8_certified_Supplement_39.txt) |
| 17 | The twists are complex conjugation; F_7 codes for nos. 1, 8, 9 (Supplement 40) | `python3 scripts/twist_codes.py` | pass | 44 s | [log](verification/17_The_twists_are_complex_conjugation_F_7_codes_for_nos_1_8_9_S.txt) |
| 18 | All twisted Hermitian Leech lattices from the 64 self-dual F_7 codes (Supplement 41) | `python3 scripts/twisted_structures.py` | pass | 184 s | [log](verification/18_All_twisted_Hermitian_Leech_lattices_from_the_64_self_dual_F.txt) |
| 19 | Structure no. 7 and the K3 surfaces with a symmetry of order 7 (Supplements 50-52) | `python3 scripts/k3_order7.py` | pass | 24 s | [log](verification/19_Structure_no_7_and_the_K3_surfaces_with_a_symmetry_of_order_.txt) |
| 20 | Adinkra codes, Construction A lattices, frames, 1152 and 675, isomorphisms and the 71x71 grid (Supplement 53) | `python3 scripts/adinkra_codes.py` | pass | 13 s | [log](verification/20_Adinkra_codes_Construction_A_lattices_frames_1152_and_675_is.txt) |
| 21 | Logged registry entries regenerated with base-rate controls (Supplement 54) | `python3 scripts/registry_logged_sweep.py` | pass | 2 s | [log](verification/21_Logged_registry_entries_regenerated_with_base_rate_controls_.txt) |
| 22 | The 71/127 lock on the Brocard-Pell unit, 4 <= n <= 55 (Supplement 55) | `python3 scripts/brocard_lock127.py` | pass | 6 s | [log](verification/22_The_71_127_lock_on_the_Brocard_Pell_unit_4_n_55_Supplement_5.txt) |
| 23 | Wilson's quaternionic Leech lattice, W as a scalar, the Hurwitz orders in 2.A7 (Supplements 56-57) | `python3 scripts/quaternionic_leech.py` | pass | 289 s | [log](verification/23_Wilson_s_quaternionic_Leech_lattice_W_as_a_scalar_the_Hurwit.txt) |
| 24 | The prime word in PSL(2,Z), prime constellations and the twin-admissible box (Supplement 58) | `python3 scripts/prime_word_psl2z.py` | pass | 26 s | [log](verification/24_The_prime_word_in_PSL_2_Z_prime_constellations_and_the_twin_.txt) |
| 25 | Reduction theorem, xi irrational, twin variance law from Hardy-Littlewood (Supplement 59) | `python3 scripts/twin_box_variance.py` | pass | 17 s | [log](verification/25_Reduction_theorem_xi_irrational_twin_variance_law_from_Hardy.txt) |
| 26 | Base-free Kaprekar maps on prime factors and the collapse criterion (Supplement 60) | `python3 scripts/kaprekar_collapse.py` | pass | 15 s | [log](verification/26_Base_free_Kaprekar_maps_on_prime_factors_and_the_collapse_cr.txt) |
| 27 | Lab observations, Correction 29.4.1 (Supplement 30) | `python3 scripts/lab_observations.py` | pass | 58 s | [log](verification/27_Lab_observations_Correction_29_4_1_Supplement_30.txt) |
| 28 | QR family and the [72,36,16] question (Supplement 31) | `python3 scripts/code72.py` | pass | 216 s | [log](verification/28_QR_family_and_the_72_36_16_question_Supplement_31.txt) |
| 29 | Order-5 automorphism of a putative [72,36,16] code (Supplement 32) | `python3 scripts/code72_order5.py` | pass | 39 s | [log](verification/29_Order_5_automorphism_of_a_putative_72_36_16_code_Supplement_.txt) |
| 30 | Brocard-Pell dictionary (Theorems 2.1, 4.1; Prop 2.0) | `python3 scripts/brocard_pell.py --upto 16 --prop20 20000` | pass | 0 s | [log](verification/30_Brocard_Pell_dictionary_Theorems_2_1_4_1_Prop_2_0.txt) |
| 31 | Brocard-Pell audit (Supplement 43) | `python3 scripts/brocard_audit.py --full` | pass | 25 s | [log](verification/31_Brocard_Pell_audit_Supplement_43.txt) |
| 32 | Brocard-Pell audit, independent cross-check with SymPy (Supplement 43, Part D) | `python3 research/brocard/crosscheck_sympy.py` | pass | 87 s | [log](verification/32_Brocard_Pell_audit_independent_cross_check_with_SymPy_Supple.txt) |
| 33 | Brocard hunter self-test (Supplement 44) | `python3 scripts/brocard_hunter.py --selftest` | pass | 10 s | [log](verification/33_Brocard_hunter_self_test_Supplement_44.txt) |
| 34 | What would shrink the Brocard search (Supplement 45) | `python3 scripts/brocard_bounds.py --selftest` | pass | 9 s | [log](verification/34_What_would_shrink_the_Brocard_search_Supplement_45.txt) |
| 35 | The exponent of a Brocard solution is 1, 2, 3 or 6 (Supplement 46) | `python3 scripts/brocard_j.py --selftest` | pass | 8 s | [log](verification/35_The_exponent_of_a_Brocard_solution_is_1_2_3_or_6_Supplement_.txt) |
| 36 | The class groups behind Open 45.8 (Supplement 47) | `python3 scripts/brocard_class.py --selftest` | pass | 4 s | [log](verification/36_The_class_groups_behind_Open_45_8_Supplement_47.txt) |
| 37 | The ledger for Open 46.6 (Supplement 48) | `python3 scripts/brocard_ledger.py --selftest` | pass | 3 s | [log](verification/37_The_ledger_for_Open_46_6_Supplement_48.txt) |
| 38 | Supplements 46 and 48, independent recomputation with mpmath and NumPy (Review 48.6) | `python3 research/brocard/audit_46_48.py` | pass | 32 s | [log](verification/38_Supplements_46_and_48_independent_recomputation_with_mpmath_.txt) |
| 39 | Z/5040Z identities (Section 9) | `python3 scripts/ring5040.py` | pass | 0 s | [log](verification/39_Z_5040Z_identities_Section_9.txt) |
| 40 | Geometric Sorting (baseline §3; Supplement 25) | `python3 scripts/gs_rotation.py --full` | pass | 1 s | [log](verification/40_Geometric_Sorting_baseline_3_Supplement_25.txt) |
| 41 | Golay standard (Supplement 22) | `python3 scripts/golay_standard.py` | pass | 0 s | [log](verification/41_Golay_standard_Supplement_22.txt) |
| 42 | H = 2.A8 on the octonionic Leech lattice (Supplement 23) | `python3 scripts/octoleech_symmetry.py --order` | pass | 8 s | [log](verification/42_H_2_A8_on_the_octonionic_Leech_lattice_Supplement_23.txt) |
| 43 | Gross-Zagier predictor (Supplement 24.A3) | `python3 scripts/gross_zagier.py -43 -163 \| tee gz.txt && grep -qx 'J(-43,-163)^2 = +- 2^38 \* 3^12 \* 5^6 \* 7^6 \* 37^2 \* 433^2' gz.txt` | pass | 0 s | [log](verification/43_Gross_Zagier_predictor_Supplement_24_A3.txt) |
| 44 | Archive audit (Supplement 24 Part B) | `python3 scripts/archive_checks.py --full` | pass | 1 s | [log](verification/44_Archive_audit_Supplement_24_Part_B.txt) |
