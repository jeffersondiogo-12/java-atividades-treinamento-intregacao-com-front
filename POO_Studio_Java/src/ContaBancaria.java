public class ContaBancaria {
    private String titular;
    private double saldo;

    public ContaBancaria(String titular) {
        this.titular = titular;
        this.saldo = 0.0;
    }

    public void depositar(double valor) {
        if (valor > 0) {
            saldo += valor;
            System.out.println("+ Depósito: R$ " + valor);
        }
    }

    public void sacar(double valor) {
        if (valor > 0 && valor <= saldo) {
            saldo -= valor;
            System.out.println("- Saque: R$ " + valor);
        } else {
            System.out.println("x Saque negado (Saldo insuficiente ou valor inválido)");
        }
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        ContaBancaria conta = new ContaBancaria(args[0]);
        System.out.println("Conta de: " + args[0]);
        
        conta.depositar(Double.parseDouble(args[1]));
        conta.sacar(Double.parseDouble(args[2]));
        
        System.out.println("=== Saldo Final: R$ " + conta.saldo + " ===");
    }
}