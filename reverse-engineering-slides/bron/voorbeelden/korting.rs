struct Klant { naam: String, punten: i32 }

#[inline(never)]
fn bereken_korting(klant: &Klant, code: Option<&str>) -> Result<i32, String> {
    let code = code.ok_or_else(|| "geen code".to_string())?;
    let mut korting = 0;
    if klant.punten > 100 { korting += 10; }
    if code == "AP-2026" { korting += 25; }
    Ok(korting)
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let punten = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(0);
    let klant = Klant { naam: "Noor".into(), punten };
    match bereken_korting(&klant, args.get(2).map(|s| s.as_str())) {
        Ok(k) => println!("{} krijgt {}% korting", klant.naam, k),
        Err(e) => println!("fout: {e}"),
    }
}
