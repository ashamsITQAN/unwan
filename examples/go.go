// The topic an ayah falls in, and its title. Go 1.21+:  go run go.go 2 255
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"strconv"
)

const base = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/"

type Part struct {
	From   int    `json:"from"`
	To     int    `json:"to"`
	Title  string `json:"title"`
	Status string `json:"status"`
}
type Topic struct {
	Part
	Surah int    `json:"surah"`
	Parts []Part `json:"parts"`
}

func get(path string, v any) {
	r, err := http.Get(base + path)
	if err != nil {
		panic(err)
	}
	defer r.Body.Close()
	if err := json.NewDecoder(r.Body).Decode(v); err != nil {
		panic(err)
	}
}

func label(p Part) string {
	s := fmt.Sprintf("«%s» (%d-%d)", p.Title, p.From, p.To)
	if p.Status == "proposed" {
		s += "  [proposed, awaiting review]"
	}
	return s
}

func main() {
	surah, ayah := 2, 255
	if len(os.Args) > 2 {
		surah, _ = strconv.Atoi(os.Args[1])
		ayah, _ = strconv.Atoi(os.Args[2])
	}
	var version struct{ Version string `json:"version"` } // keep it, and take the data again when it changes
	get("version.json", &version)
	var db struct{ Topics []Topic `json:"topics"` }
	get("data/unwan.json", &db)
	fmt.Printf("version %s, %d:%d\n", version.Version, surah, ayah)
	for _, t := range db.Topics {
		if t.Surah != surah || ayah < t.From || ayah > t.To {
			continue
		}
		fmt.Println("topic:", label(t.Part))
		for _, p := range t.Parts {
			if ayah >= p.From && ayah <= p.To {
				fmt.Println("part: ", label(p))
			}
		}
		return
	}
	fmt.Println("no topic covers this ayah")
}
