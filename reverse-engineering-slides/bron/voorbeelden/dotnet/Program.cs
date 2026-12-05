using System;

record Klant(string Naam, int Punten);

static class Program
{
    static int BerekenKorting(Klant klant, string code)
    {
        int korting = 0;
        if (klant.Punten > 100) korting += 10;
        if (code == "AP-2026") korting += 25;
        return korting;
    }

    static void Main(string[] args)
    {
        var klant = new Klant("Noor", int.Parse(args[0]));
        Console.WriteLine($"{klant.Naam} krijgt {BerekenKorting(klant, args[1])}% korting");
    }
}
