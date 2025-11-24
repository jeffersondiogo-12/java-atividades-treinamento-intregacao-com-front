public class Termometro {
    public static void main(String[] args) {
        if (args.length < 1) return;
        double c = Double.parseDouble(args[0]);
        System.out.println("Temp: " + c + "°C");
        System.out.println("Fahrenheit: " + (c * 1.8 + 32));
    }
}