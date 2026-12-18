CXXFLAGS=-std=c++20 -O2 -Wall -Wextra -pthread
LDLIBS=-lrt
LDFLAGS=-pthread
LINK.o=$(LINK.cc)

.PHONY: all clean

shop:: shop.o zutatengenerator.o sema.o
all: shop

clean:
	rm -f *.o core shop

