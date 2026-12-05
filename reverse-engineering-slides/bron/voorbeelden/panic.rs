#[inline(never)]
fn kies(punten: &[i32], i: usize) -> i32 {
    punten[i]
}

fn main() {
    let punten = [50, 150, 200];
    let i = std::env::args().count() + 4;  // 5
    println!("{}", kies(&punten, i));
}
