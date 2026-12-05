#[inline(never)]
fn grootste<T: PartialOrd + Copy>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

fn main() {
    println!("{}", grootste(3, 7));      // T = i32
    println!("{}", grootste(2.5, 1.5));  // T = f64
    println!("{}", grootste('a', 'z'));  // T = char
}
