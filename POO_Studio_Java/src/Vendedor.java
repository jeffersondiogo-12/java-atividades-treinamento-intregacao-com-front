public class Vendedor {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String nome = args[0];
        double base = Double.parseDouble(args[1]);
        double vendas = Double.parseDouble(args[2]);
        double total = base + (vendas * 0.10);
        
        System.out.println("Vendedor: " + nome);
        System.out.println("Base: " + base + " | Comissão (10%): " + (vendas*0.1));
        System.out.println("Salário Final: R$ " + total);
    }
}