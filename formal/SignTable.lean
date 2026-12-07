-- Finite sign-table proof draft. CI compilation required before claiming verification.
inductive Sign where
  | p | n | t
  deriving DecidableEq, Repr

open Sign

def smul : Sign → Sign → Sign
  | p, p => p
  | p, n => n
  | p, t => p
  | n, p => n
  | n, n => p
  | n, t => t
  | t, p => p
  | t, n => t
  | t, t => n

def twist : Sign → Sign
  | p => p
  | n => t
  | t => n

theorem mul_comm (a b : Sign) : smul a b = smul b a := by
  cases a <;> cases b <;> rfl

theorem neg_involution (a : Sign) : smul n (smul n a) = a := by
  cases a <;> rfl

theorem plecc_involution (a : Sign) : smul t (smul t a) = a := by
  cases a <;> rfl

theorem twist_involution (a : Sign) : twist (twist a) = a := by
  cases a <;> rfl

theorem twist_is_t_action (a : Sign) : twist a = smul t a := by
  cases a <;> rfl

theorem nonassoc : smul (smul p n) t ≠ smul p (smul n t) := by
  decide

theorem positive_merges : smul p p = smul p t := by rfl

theorem no_unit (e : Sign) : ¬ (∀ a : Sign, smul e a = a) := by
  intro h
  cases e with
  | p =>
    have hn : p ≠ t := by decide
    exact hn (h t)
  | n =>
    have hn : n ≠ p := by decide
    exact hn (h p)
  | t =>
    have hn : t ≠ n := by decide
    exact hn (h n)

-- D008: the forward rotation is composition of the two involutions.
def rotate : Sign → Sign
  | p => n
  | n => t
  | t => p

theorem rotate_is_composition (a : Sign) : rotate a = smul n (smul t a) := by
  cases a <;> rfl

theorem rotate_order_three (a : Sign) : rotate (rotate (rotate a)) = a := by
  cases a <;> rfl

theorem rotate_no_fixed_point (a : Sign) : rotate a ≠ a := by
  cases a <;> decide

def squareSign (a : Sign) : Sign := smul a a

theorem square_positive_preimages (a : Sign) : squareSign a = p ↔ a = p ∨ a = n := by
  cases a <;> decide

theorem square_negative_preimage (a : Sign) : squareSign a = n ↔ a = t := by
  cases a <;> decide

theorem square_no_pleccative (a : Sign) : squareSign a ≠ t := by
  cases a <;> decide

theorem cube_sign (a : Sign) : smul (smul a a) a = a := by
  cases a <;> rfl
