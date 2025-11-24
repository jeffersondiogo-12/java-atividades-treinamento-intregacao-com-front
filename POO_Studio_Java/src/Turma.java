public class Turma {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String disc = args[0];
        String prof = args[1];
        int qtd = Integer.parseInt(args[2]);
        
        System.out.println("Disciplina: " + disc + " (" + prof + ")");
        System.out.println("Alunos matriculados: " + qtd);
        System.out.println("Capacidade (40): " + (qtd >= 40 ? "LOTADA" : "Vagas disponíveis"));
    }
}