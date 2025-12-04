#include <iostream>
#include <cstdlib>
#include <string>

int main(){
    std::string rotacion;
    int contador = 50;
    int res = 0;
    while (std::cin >> rotacion){
        // si es L es - 
        // si es R es +
        int contador_new = contador;
        char letra = rotacion[0];
        int valor = std::stoi(rotacion.substr(1));
        if (letra == 'L'){
            contador_new -= valor;
        }
        else if (letra == 'R'){
            contador_new += valor;
        }
        res += abs(contador_new / 100 - contador / 100);
        contador = contador_new;
    }
    
    std::cout << res;
    return 0;     
}