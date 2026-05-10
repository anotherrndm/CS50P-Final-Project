import project
import csv
import os

def test_translate_to():
    assert project.translate_to("nix") == "ix-nay"
    assert project.translate_to("Nix") == "Ix-nay"
    assert project.translate_to("Nix.") == "Ix-nay."
    assert project.translate_to("ix.") == "ix-yay."
    assert project.translate_to("shrift Miss don't") == "ift-shray Iss-may on't-day"


def test_translate_from():
    assert project.translate_from("eight-yay") == "eight"
    assert project.translate_from("Ello-hay") == "Hello"
    assert project.translate_from("at's-whay up-yay?") == "what's up?"
    assert project.translate_from("A-yay an-may, a-yay an-play, a-yay anal-cay, Anama-pay.") == "A man, a plan, a canal, Panama."


def test_rewrite_file(tmp_path):
    input = tmp_path / "hello.txt"
    input.write_text("hello world\n")
    os.chdir(tmp_path)
    project.rewrite_file("hello.txt")
    output = tmp_path / "ello-hay.txt"
    assert output.exists()
    assert output.read_text().strip() == "ello-hay orld-way"

    input = tmp_path / "test.csv"
    input.write_text("name,job\neliot, student\n")
    os.chdir(tmp_path)
    project.rewrite_file("test.csv")
    output = tmp_path / "est-tay.csv"
    assert output.exists()
    with open(output) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    assert rows[0]["ame-nay"] == "eliot-yay"
    assert rows[0]["ob-jay"] == "udent-stay"



