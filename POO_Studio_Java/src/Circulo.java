public class Circulo {
    double raio;

    public double getArea() { return Math.PI * Math.pow(raio, 2); }
    public double getCircunferencia() { return 2 * Math.PI * raio; }

    public static void main(String[] args) {
        if (args.length < 1) return;
        Circulo c = new Circulo();
        c.raio = Double.parseDouble(args[0]);
        System.out.printf("Raio: %.2f | Área: %.2f | Circunferência: %.2f\n", c.raio, c.getArea(), c.getCircunferencia());
    }
}