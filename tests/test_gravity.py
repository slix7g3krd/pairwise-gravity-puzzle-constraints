import pytest
import game.gravity as mod

CASES = [
    ("grv_gravity_vector_snapshot", (1,)),
    ("grv_socket_basis_transform", (1,)),
    ("grv_constraint_iteration_converge", (1,)),
    ("grv_plate_combo_debounce", (1,)),
    ("grv_fixedpoint_replay", (1,)),
    ("grv_flip_transition_blend", (1,)),
    ("grv_multi_body_constraint_graph", (1,)),
    ("load_gravity", (1,)),
    ("step_gravity", (1,)),
    ("present_gravity", (1,)),
    ("validate_gravity", (1,)),
    ("metrics_gravity", (1,)),
    ("audit_gravity", (1,)),
    ("fallback_gravity", (1,)),
    ("determinism_gravity", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
