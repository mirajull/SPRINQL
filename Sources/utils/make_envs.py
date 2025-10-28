
import os
import gymnasium as gym

def make_env(args):
    """
    Create and return an instance of the specified environment.

    Args:
        args (object): An object containing the environment name.

    Returns:
        object: An instance of the specified environment.

    """
    # Prefer headless rendering backends by default to avoid X server requirements
    os.environ.setdefault("MUJOCO_GL", "egl")

    # Try the configured environment first
    try:
        return gym.make(args.env.name)
    except Exception as e:
        # If mujoco_py is missing (common on v3), try newer Mujoco env versions available in Gymnasium
        msg = str(e)
        if args.env.name.endswith("-v3") and (
            "mujoco_py" in msg or "Could not import mujoco_py" in msg
        ):
            base = args.env.name[:-3]
            for ver in ("-v5", "-v4"):
                alt_name = base + ver
                try:
                    print(f"[make_env] Falling back from {args.env.name} to {alt_name} (mujoco-py not available)")
                    return gym.make(alt_name)
                except Exception:
                    continue
        # Re-raise original exception if no fallback worked
        raise