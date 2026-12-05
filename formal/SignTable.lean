-- Draft, not checked in the current environment. No sorry or axioms.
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
