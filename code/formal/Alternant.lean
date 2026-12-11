import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Algebra.BigOperators.Intervals

/- Integer numerators of factorial moments. Rows are indexed by permutations
of (0,...,m-1), the signs are the alternating row relation. -/
namespace SimplexAlternant
open Finset Matrix

variable {m : ℕ}

theorem increasing_bound (f : Fin m ↪o ℕ) (i : Fin m) : i.val ≤ f i := by
  cases m with
  | zero => exact Fin.elim0 i
  | succ n =>
    induction i using Fin.induction with
    | zero => exact Nat.zero_le _
    | succ i ih => exact Nat.succ_le_of_lt (lt_of_le_of_lt ih (f.strictMono Fin.castSucc_lt_succ))

theorem distinct_weight (b : Fin m → ℕ) (h : Function.Injective b) :
    m * (m - 1) / 2 ≤ ∑ i, b i := by
  let S := univ.image b
  have hs : S.card = m := by simp [S, card_image_of_injective _ h]
  let e := S.orderEmbOfFin hs
  calc
    m * (m - 1) / 2 = ∑ i : Fin m, i.val := by
      simpa using ((Fin.sum_univ_eq_sum_range (fun x => x) m).trans (sum_range_id m)).symm
    _ ≤ ∑ i, e i := sum_le_sum fun i _ => increasing_bound e i
    _ = ∑ j ∈ S, j := by
      apply sum_bij (fun i _ => e i)
      · exact fun i _ => S.orderEmbOfFin_mem hs i
      · exact fun _ _ _ _ heq => e.injective heq
      · intro j hj
        have hm : j ∈ Set.range e := by rw [show Set.range e = ↑S from S.range_orderEmbOfFin hs]; exact hj
        obtain ⟨i, hi⟩ := hm
        exact ⟨i, mem_univ i, hi⟩
      · exact fun _ _ => rfl
    _ = ∑ i, b i := sum_image (f := fun j => j) h.injOn

def alternating (w : ℕ → ℕ → ℕ) (b : Fin m → ℕ) : ℤ :=
  ∑ σ : Equiv.Perm (Fin m), Equiv.Perm.sign σ • ∏ i, (w (σ i).val (b i) : ℤ)

theorem alternating_det (w : ℕ → ℕ → ℕ) (b : Fin m → ℕ) :
    alternating w b = (Matrix.of fun i j : Fin m => (w i.val (b j) : ℤ)).det :=
  by rw [Matrix.det_apply]; rfl

theorem alternating_low (w : ℕ → ℕ → ℕ) (b : Fin m → ℕ)
    (hw : (∑ i, b i) < m * (m - 1) / 2) : alternating w b = 0 := by
  have hn : ¬ Function.Injective b := fun h => (not_le.mpr hw) (distinct_weight b h)
  unfold Function.Injective at hn
  push Not at hn
  obtain ⟨i, j, hij, hne⟩ := hn
  rw [alternating_det]
  exact det_zero_of_column_eq hne fun k => by simp [hij]

theorem rising_low (b : Fin m → ℕ) (hw : (∑ i, b i) < m * (m - 1) / 2) :
    alternating Nat.ascFactorial b = 0 := alternating_low _ b hw

theorem falling_top (m : ℕ) :
    alternating Nat.descFactorial (fun i : Fin m => i.val) =
    ∏ i : Fin m, (i.val.factorial : ℤ) := by
  rw [alternating_det, Matrix.det_of_lowerTriangular]
  · simp [Nat.descFactorial_self]
  · intro i j hij
    have hlt : i.val < j.val := hij
    simp [Nat.descFactorial_eq_zero_iff_lt.mpr hlt]

theorem numerical_first_failure :
    alternating Nat.descFactorial (fun i : Fin 5 => i.val) = 288 := by
  rw [falling_top]
  simp [Fin.prod_univ_succ, Nat.factorial]

#check rising_low
#check falling_top
#check numerical_first_failure
#print axioms distinct_weight
#print axioms rising_low
#print axioms falling_top
#print axioms numerical_first_failure
end SimplexAlternant
