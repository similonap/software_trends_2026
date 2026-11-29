// lezer: leest elk bestand dat je meegeeft en drukt het af.
// Het programma vraagt nergens om toestemming: het probeert gewoon.
// Of het lukt, beslist de runtime die het uitvoert.
//
// Gebouwd door de docent met:
//   rustup target add wasm32-wasip1
//   cargo build --release --target wasm32-wasip1
use std::env;
use std::fs;

fn main() {
    // De argumenten van de opdrachtregel, zonder de naam van het programma zelf.
    let paden: Vec<String> = env::args().skip(1).collect();

    if paden.is_empty() {
        println!("Geef een of meer bestanden mee, bv.: npm run wasi -- /data/boodschappen.txt");
    }

    // Voor elk pad: probeer het bestand te lezen.
    // Lukt het, druk dan de inhoud af. Lukt het niet, druk dan de fout af.
    for pad in &paden {
        match fs::read_to_string(pad) {
            Ok(inhoud) => println!("OK   {pad}\n{}\n", inhoud.trim_end()),
            Err(fout) => println!("FOUT {pad}: {fout}\n"),
        }
    }

    // Omgevingsvariabelen bevatten vaak paden, gebruikersnamen of zelfs sleutels.
    // Tel hoeveel het programma er ziet, en zoek API_SLEUTEL.
    println!("Omgevingsvariabelen die ik zie: {}", env::vars().count());
    match env::var("API_SLEUTEL") {
        Ok(waarde) => println!("API_SLEUTEL = {waarde}"),
        Err(_) => println!("API_SLEUTEL: niet gevonden"),
    }
}
