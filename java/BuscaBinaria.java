package dsa.java;

public class BuscaBinaria {

    // Busca binária

    public int search(int[] arr, int item) {
        int n = arr.length; 
        int alto = n - 1;
        int baixo = 0;

        while (baixo <= alto) {
            int meio = (alto + baixo) / 2; // Índice do elemento do meio
            int chute = arr[meio];

            if(chute > item) {
                alto = meio - 1;
            }
        }


        return 2;
    }

    public static void main(String[] args) {

    }    
}
