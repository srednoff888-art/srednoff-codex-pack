fn first_word(source: &str) -> Option<&str> {
    source.split_whitespace().next()
}

#[test]
fn borrow_or_move_depends_on_the_work_lifetime() {
    let text = String::from("alpha beta");
    assert_eq!(first_word(&text), Some("alpha"));

    let answer = std::thread::spawn(move || first_word(&text).map(str::to_owned))
        .join()
        .expect("worker must finish");
    assert_eq!(answer.as_deref(), Some("alpha"));
}
