fn met_bonus(punten: i32) -> i32 { punten + 10 }

#[inline(never)]
fn totaal(punten: i32) -> i32 { met_bonus(punten) * 2 }

fn main() {
    let punten = std::env::args().count() as i32;
    println!("{}", totaal(punten));  // 22
}
