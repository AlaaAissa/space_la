from linalg import Vec2


def close(a, b):
    return abs(a - b) < 1e-9

def test_add():
    v = Vec2(2, 1) + Vec2(3, 4)
    assert v.x == 5 and v.y == 5


def test_sub():
    v = Vec2(14, 6) - Vec2(2, 1)
    assert v.x == 12 and v.y == 5


def test_mul():
    v = Vec2(3, 4) * 2
    assert v.x == 6 and v.y == 8


def test_norm():
    assert close(Vec2(3, 4).norm(), 5)
    assert close(Vec2(12, 5).norm(), 13)


def test_normalize():
    u = Vec2(12, 5).normalize()
    assert close(u.norm(), 1)
    assert close(u.x, 12 / 13)
    assert close(u.y, 5 / 13)


def test_dot():
    facing = Vec2(0.6, 0.8)
    assert close(facing.dot(Vec2(12, 5)), 11.2)
    assert close(facing.dot(Vec2(-4, -3)), -4.8)
    assert close(facing.dot(Vec2(4, -3)), 0)

test_norm()
test_add()
test_sub()
test_mul()
test_normalize()
test_dot()
print("All tests passed")