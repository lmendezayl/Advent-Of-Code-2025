#include <iostream>
#include <vector>
#include <string>

int main(){
    std::string rotacion;
    int contador = 50;
    int res = 0;
    while (std::cin >> rotacion){
        // si es L es - 
        // si es R es +
        char letra = rotacion[0];
        int valor = std::stoi(rotacion.substr(1));
        if (letra == 'L'){
            contador -= valor;
        } // el problema es que el operador [] retorna un puntero
        else if (letra == 'R'){
            contador += valor;
        }
        if (contador % 100 == 0){
            res++;
        }
    }
    
    std::cout << res;
    return 0;     
}