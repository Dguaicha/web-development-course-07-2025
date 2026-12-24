import java.util.ArrayList;

public class ListaGeneral {
    public static void main(String[] args) {
        // Ejemplo de uso de listas en Java

        ArrayList<String> paises = new ArrayList<>();
        paises.add("España");
        paises.add("Francia");
        paises.add("Alemania");

        System.out.println("------PAISES 1 ------");
        for (String pais : paises) {
            System.out.println(pais);
        }

        paises.add(1, "Italia");
        System.out.println("------PAISES 2 ------");
        for (String pais : paises) {
            System.out.println(pais);
        }
    }
}
