public class Jogo {
    String nick;
    int pontos = 0;
    int nivel = 1;

    public void ganharPontos(int p) {
        pontos += p;
        if (pontos >= 100) {
            nivel++;
            pontos -= 100;
            System.out.println("LEVEL UP! Nível " + nivel);
        }
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Jogo j = new Jogo();
        j.nick = args[0];
        int pts = Integer.parseInt(args[1]);
        
        System.out.println("Jogador: " + j.nick + " (Lvl " + j.nivel + ")");
        System.out.println("Ganhando " + pts + " pontos...");
        j.ganharPontos(pts);
        System.out.println("Status Final: Lvl " + j.nivel + " | XP: " + j.pontos);
    }
}