import numpy as np


def continued_fraction(x: np.ndarray, t: float, depth: int = 12) -> np.ndarray:
  """Evaluates a truncated time-dependent continued fraction at coordinate(s) x."""
  # Time-varying coefficients a_n(t) and b_n(t)
  a_n = lambda n: 1.5 + 0.4 * np.sin(0.7 * t + n * 0.6)
  b_n = lambda n: 0.35 + 0.2 * np.cos(1.1 * t - n * 0.4)

  # Start from the deepest truncated layer and work upward
  val = a_n(depth) + 0.1 * x
  for n in range(depth - 1, 0, -1):
    val = a_n(n) + b_n(n) / (val + 1e-6)  # small guard against division by zero

  # Base term a_0(t) modulated by x
  return a_0(t, x) + b_n(0) / (val + 1e-6)


def a_0(t: float, x: np.ndarray) -> np.ndarray:
  return 1.0 + 0.5 * np.cos(0.9 * t + x)


def mystery_differential_action(
    x: np.ndarray,
    t: float,
    max_order: int = 4,
    depth: int = 12,
    h: float = 1e-3,
) -> np.ndarray:
  """Applies a truncated 'unknown' differential operator sum_{k=0}^{K} alpha_k(t) d^k/dx^k

  to the time-dependent continued fraction using central finite differences.
  """
  # "Unknown" time-varying weights alpha_k(t) for each derivative order k
  rng = np.random.default_rng(42)
  phases = rng.uniform(0, 2 * np.pi, size=max_order + 1)
  freqs = rng.uniform(0.3, 1.8, size=max_order + 1)
  amps = np.array([1.0 / (k + 1.0) for k in range(max_order + 1)])

  alphas = amps * np.sin(freqs * t + phases)

  # Compute derivatives d^k f / dx^k on a small stencil around x
  # Using a grid of points spaced by h so higher derivatives stay accurate
  stencil_radius = max_order + 2
  offsets = np.arange(-stencil_radius, stencil_radius + 1) * h
  # Shape: (len(x), len(offsets))
  x_grid = x[:, None] + offsets[None, :]
  f_grid = np.array([continued_fraction(col, t, depth=depth) for col in x_grid.T]).T

  # Finite difference derivative along axis 1, evaluated at center index `stencil_radius`
  center = stencil_radius
  result = np.zeros_like(x, dtype=float)
  current_deriv = f_grid.copy()

  for k in range(max_order + 1):
    if k > 0:
      current_deriv = np.diff(current_deriv, axis=1) / h
      # Trim edges as finite differences shrink the array
      trim = current_deriv.shape[1] // 2
      val_at_x = current_deriv[:, trim]
    else:
      val_at_x = current_deriv[:, center]

    result += alphas[k] * val_at_x

  return result


def simulate(
    t_max: float = 10.0,
    dt: float = 0.05,
    x_points: int = 9,
    depth: int = 12,
    max_order: int = 4,
):
  """Runs the time-evolution simulation and prints snapshots of |Psi(x, t)|."""
  x = np.linspace(-2.0, 2.0, x_points)
  times = np.arange(0.0, t_max + dt, dt)

  # Track accumulated phase for time-evolution operator U(t) = exp(-i * integral omega(tau) d_tau)
  accumulated_phase = 0.0

  print(
      f"{'t':>6} | {'Re(Psi[mid])':>12} | {'Im(Psi[mid])':>12} | {'|Psi| mean':>11}"
  )
  print("-" * 52)

  mid_idx = x_points // 2

  for idx, t in enumerate(times):
    if idx > 0:
      # Time-varying frequency omega(t)
      omega_prev = 1.2 + 0.5 * np.sin(0.8 * (t - dt))
      omega_curr = 1.2 + 0.5 * np.sin(0.8 * t)
      accumulated_phase += 0.5 * (omega_prev + omega_curr) * dt

    time_evol_factor = np.exp(-1j * accumulated_phase)
    diff_out = mystery_differential_action(
        x, t, max_order=max_order, depth=depth
    )
    psi = time_evol_factor * diff_out

    if idx % 20 == 0 or idx == len(times) - 1:
      print(
          f"{t:6.2f} | {psi[mid_idx].real:12.5f} | {psi[mid_idx].imag:12.5f} |"
          f" {np.mean(np.abs(psi)):11.5f}"
      )


if __name__ == "__main__":
  simulate()
