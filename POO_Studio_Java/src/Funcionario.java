public class Funcionario {
    String nome, cargo;
    double salario;

    public void aumentarSalario(double porcentagem) {
        this.salario += this.salario * (porcentagem / 100);
    }

    public static void main(String[] args) {
        if (args.length < 4) return;
        Funcionario f = new Funcionario();
        f.nome = args[0];
        f.cargo = args[1];
        f.salario = Double.parseDouble(args[2]);
        double aumento = Double.parseDouble(args[3]);

        System.out.println("Funcionário: " + f.nome + " | Salário Atual: " + f.salario);
        f.aumentarSalario(aumento);
        System.out.println(">>> Aplicando aumento de " + aumento + "%");
        System.out.println("Novo Salário: R$ " + f.salario);
    }
}