public class Retangulo {
    double base, altura;

    public double getArea() { return base * altura; }
    public double getPerimetro() { return 2 * (base + altura); }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Retangulo r = new Retangulo();
        r.base = Double.parseDouble(args[0]);
        r.altura = Double.parseDouble(args[1]);
        System.out.println("Retângulo [" + r.base + "x" + r.altura + "]");
        System.out.println("Área: " + r.getArea());
        System.out.println("Perímetro: " + r.getPerimetro());
    }
}