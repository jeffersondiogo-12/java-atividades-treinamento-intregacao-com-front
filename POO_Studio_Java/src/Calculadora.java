public class Calculadora {
    public static void main(String[] args) {
        if (args.length < 2) return;
        double a = Double.parseDouble(args[0]);
        double b = Double.parseDouble(args[1]);

        System.out.println("Operações com " + a + " e " + b + ":");
        System.out.println("Soma: " + (a+b));
        System.out.println("Subtração: " + (a-b));
        System.out.println("Multiplicação: " + (a*b));
        System.out.println("Divisão: " + (b != 0 ? (a/b) : "Indefinida"));
    }
}