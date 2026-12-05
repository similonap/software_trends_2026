public class Korting {
    record Klant(String naam, int punten) {}

    static int berekenKorting(Klant klant, String code) {
        int korting = 0;
        if (klant.punten() > 100) korting += 10;
        if (code.equals("AP-2026")) korting += 25;
        return korting;
    }

    public static void main(String[] args) {
        Klant klant = new Klant("Noor", Integer.parseInt(args[0]));
        System.out.println(klant.naam() + " krijgt " + berekenKorting(klant, args[1]) + "% korting");
    }
}
