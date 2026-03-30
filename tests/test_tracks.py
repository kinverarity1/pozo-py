import pytest
import ood.selectors as s
import ood.exceptions as e
import pozo_bugfix_fork.traces
import pozo_bugfix_fork.axes
import pozo_bugfix_fork.tracks

index = [1, 2, 3, 4]
values = [0, 1, 1, 0]
index2 = [5, 6, 7, 8]
values2 = [2, 3, 4, 5]

e.NameConflictException.default_level = e.ErrorLevel.IGNORE
e.MultiParentException.default_level = e.ErrorLevel.IGNORE

d1 = pozo_bugfix_fork.traces.Trace(values, depth=index, mnemonic="md1")
d2 = pozo_bugfix_fork.traces.Trace(values, depth=index, mnemonic="d2")
d3 = pozo_bugfix_fork.traces.Trace(values2, depth=index, name="d3") # we don't really support axes/track names anymore
# they will be same
d4 = pozo_bugfix_fork.traces.Trace(values2, depth=index, mnemonic="md4")
d5 = pozo_bugfix_fork.traces.Trace(values, depth=index2, mnemonic="md5")
d6 = pozo_bugfix_fork.traces.Trace(values, depth=index2, mnemonic="md6")
d7 = pozo_bugfix_fork.traces.Trace(values2, depth=index2, mnemonic="md7")
d8 = pozo_bugfix_fork.traces.Trace(values2, depth=index2, mnemonic="md8")
a1 = pozo_bugfix_fork.axes.Axis()
a2 = pozo_bugfix_fork.axes.Axis()
a3 = pozo_bugfix_fork.axes.Axis(d8)
a4 = pozo_bugfix_fork.axes.Axis(name="I have a name")
a5 = pozo_bugfix_fork.axes.Axis()
a6 = pozo_bugfix_fork.axes.Axis()
a7 = pozo_bugfix_fork.axes.Axis()
a8 = pozo_bugfix_fork.axes.Axis()


def test_user_simulation():

    wdata = pozo_bugfix_fork.tracks.Track(d1, d2, d3, d4, d5, d6, d7, d8, a1, a2, a3, a4)
    assert wdata.get_axes(a1) == [a1]
    # assert wdata.get_axes("unnamed") == [a1, a2, a3] # we don't support axes/track names anymore
    assert wdata.get_axes(s.Has_Children(d1)) == wdata.get_axes("md1")
    assert wdata.get_axes(s.Has_Children(d8)) == [wdata.get_axis("md8"), wdata.get_axis(a3)]
    a = pozo_bugfix_fork.tracks.Track()
    assert isinstance(a, pozo_bugfix_fork.tracks.Track)
    assert a.get_axes() == []
    with pytest.raises(ValueError):
        a.get_axis(None)
    assert a.pop_axes() == []
    b = pozo_bugfix_fork.tracks.Track(a1)
    assert len(b.get_axes()) ==1
    assert len(b) == 1
    # assert b.get_axis(a1.get_name()) == a1 # no more getting by name
    assert b.get_axis(a1) == a1
    assert b.get_axis(a2) is None
    assert b.get_axis('astoasi') is None # this should work
    assert b.get_axis(5) is None
    c = pozo_bugfix_fork.tracks.Track(*[a1, a2])
    d = pozo_bugfix_fork.tracks.Track(*[a1, a2], a3)
    e = pozo_bugfix_fork.tracks.Track(*[a4, a5], a6)
    assert e._count_dictionary() == 3
    assert len(e.get_axes()) == 3
    assert e._count_dictionary() == len(e.get_axes())
    assert e.get_axes() == [a4, a5, a6]
    assert e.get_axis(a4) == a4
    assert e.get_axis(a1) == None
    assert e.get_axis(a2) == None
    assert e.get_axis('astoasi') == None
    assert e.get_axis(5) == None

    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    with pytest.warns(UserWarning):
        e.add_axes(*[a5, a1]) # a1 new
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert len(e.get_axes()) == 4
    with pytest.warns(UserWarning):
        e.add_axes(a1, a8, *[a2, a4]) #a2 a8 new
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert len(e.get_axes()) == 6
    with pytest.warns(UserWarning):
        e.add_axes(*c.get_axes(), *d.get_axes(), *e.get_axes())
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert len(e.get_axes()) == 7
    assert len(e.get_axes()) != 6
    e.add_axes()
    with pytest.raises(TypeError):
        e.add_axes(None)
        e.add_axes("whatever")
    assert e.get_axes(a6, a7) == [a6]
    assert e.get_axes(a6) == [a6]
    n = len(e.get_axes())
    assert e.pop_axes(a6) == [a6]
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert n == len(e.get_axes()) + 1
    #assert e.pop_axes(a6) == [] # by default strict
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    #assert e.pop_axes(a6, a6, a6) == [] # by default strict
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    e.pop_axes(*e.get_axes())
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert len(e.get_axes()) == 0
    with pytest.warns(UserWarning):
        e.add_axes(*[a1,a2],*[a3,a4],*[a1,a4])
    assert e._count_dictionary() == len(e)
    assert e._count_dictionary() == len(e.get_axes())
    assert len(e.get_axes()) == 4
    assert e.get_axes(*[a1, a2, a3, a4]) == [a1, a2, a3, a4]
    assert e.get_axes(*[a1, a2],*[ a3, a4, a5]) == [a1, a2, a3, a4]
    assert e.get_axis(a1) == a1
    a1.set_name("test")
    # assert e.get_axis("test") == a1 # we don't do names anymore
