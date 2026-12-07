from piste.track import Arc, Straight, to_dict


def test_pieces_are_connected_in_a_loop():
    d = to_dict([Straight(2.0), Arc(2.0)], "test")
    assert d["sections"]["straight_0"] == {"type": "straight", "parameters": {"length": 2.0}}
    assert d["sections"]["arc_1"]["type"] == "arc"
    assert d["connections"] == [["straight_0.exit", "arc_1.entry"], ["arc_1.exit", "straight_0.entry"]]
