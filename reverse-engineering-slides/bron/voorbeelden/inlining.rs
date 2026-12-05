#[inline(never)]
fn met_iterator(punten: &[i32]) -> i32 {
    punten.iter().filter(|p| **p > 100).sum()
}

#[inline(never)]
fn met_lus(punten: &[i32]) -> i32 {
    let mut som = 0;
    for p in punten {
        if *p > 100 { som += *p; }
    }
    som
}

fn main() {
    let punten = [50, 150, 200];
    println!("{}", met_iterator(&punten));  // 350
    println!("{}", met_lus(&punten));       // 350
}
