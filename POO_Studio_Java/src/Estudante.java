public class Estudante {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String nome = args[0];
        double media = (Double.parseDouble(args[1]) + Double.parseDouble(args[2])) / 2;
        System.out.println("Aluno: " + nome);
        System.out.println("Média Final: " + media);
        System.out.println("Resultado: " + (media >= 6 ? "APROVADO" : "REPROVADO"));
    }
}