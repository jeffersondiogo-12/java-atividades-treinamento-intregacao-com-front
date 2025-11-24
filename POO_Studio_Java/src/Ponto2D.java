public class Ponto2D {
    public static void main(String[] args) {
        if (args.length < 2) return;
        double x = Double.parseDouble(args[0]);
        double y = Double.parseDouble(args[1]);
        double dist = Math.sqrt(Math.pow(x, 2) + Math.pow(y, 2));
        System.out.printf("Ponto (%.1f, %.1f) -> Distância da origem: %.2f\n", x, y, dist);
    }
}