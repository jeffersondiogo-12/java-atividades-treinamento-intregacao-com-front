public class FuncionarioBeneficios {
    double salarioBase;
    boolean vt, va;

    public double calcularLiquido() {
        double total = salarioBase;
        if (vt) total -= (salarioBase * 0.06);
        if (va) total += 300.0;
        return total;
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        FuncionarioBeneficios f = new FuncionarioBeneficios();
        f.salarioBase = Double.parseDouble(args[0]);
        f.vt = Boolean.parseBoolean(args[1]);
        f.va = Boolean.parseBoolean(args[2]);
        
        System.out.println("Base: " + f.salarioBase);
        System.out.println("Líquido a Receber: R$ " + f.calcularLiquido());
    }
}