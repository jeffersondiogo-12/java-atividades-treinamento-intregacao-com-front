public class Temperatura {
    double celsius;

    public double toFahrenheit() { return (celsius * 1.8) + 32; }
    public double toKelvin() { return celsius + 273.15; }

    public static void main(String[] args) {
        if (args.length < 1) return;
        Temperatura t = new Temperatura();
        t.celsius = Double.parseDouble(args[0]);
        System.out.println(t.celsius + "°C é igual a:");
        System.out.println("-> " + t.toFahrenheit() + " °F");
        System.out.println("-> " + t.toKelvin() + " K");
    }
}