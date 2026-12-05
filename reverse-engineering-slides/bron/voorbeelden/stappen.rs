#[inline(never)]
fn korting(punten: i32) -> i32 {
    if punten > 100 { 10 } else { 0 }
}

fn main() {
    let punten = std::env::args().count() as i32 * 150;
    println!("{}", korting(punten));  // 10
}
