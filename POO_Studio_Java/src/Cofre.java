public class Cofre {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String dono = args[0];
        double meta = Double.parseDouble(args[1]);
        double dep = Double.parseDouble(args[2]);
        
        System.out.println("Cofrinho de " + dono);
        System.out.println("Meta: " + meta + " | Guardado: " + dep);
        
        if (dep >= meta) System.out.println("Meta atingida! Parabéns!");
        else System.out.println("Falta guardar: R$ " + (meta - dep));
    }
}