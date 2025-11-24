public class Cliente {
    private String cpf;

    public void setCpf(String cpf) {
        String limpo = cpf.replaceAll("[^0-9]", "");
        if (limpo.length() == 11) {
            this.cpf = limpo;
            System.out.println("CPF Válido: " + this.cpf);
        } else {
            System.out.println("CPF Inválido (Deve ter 11 dígitos).");
        }
    }

    public static void main(String[] args) {
        if (args.length < 1) return;
        new Cliente().setCpf(args[0]);
    }
}