from notes_search import iter_note_files, note_has_tag, search_notes


def test_iter_note_files_ignores_other_extensions(tmp_path):
    (tmp_path / "one.md").write_text("hello", encoding="utf-8")
    (tmp_path / "two.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "image.png").write_text("ignored", encoding="utf-8")

    assert [path.name for path in iter_note_files(tmp_path)] == ["one.md", "two.txt"]


def test_search_notes_finds_keyword(tmp_path):
    note = tmp_path / "idea.md"
    note.write_text("#python\nBuild a tracker", encoding="utf-8")

    results = search_notes(tmp_path, "tracker")

    assert len(results) == 1
    assert results[0].line_number == 2


def test_search_notes_filters_by_tag(tmp_path):
    (tmp_path / "project.md").write_text("#project\nPython app", encoding="utf-8")
    (tmp_path / "personal.md").write_text("#personal\nPython book", encoding="utf-8")

    results = search_notes(tmp_path, "python", tag="project")

    assert len(results) == 1
    assert note_has_tag(results[0].file, "project") is True
