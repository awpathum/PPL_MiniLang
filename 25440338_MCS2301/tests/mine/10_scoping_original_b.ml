# Original static/dynamic scoping test B
# expect ast: (let base 4 (fun addbase n (+ n base) (let base 20 (call addbase 5))))
# expect check: OK
# expect static: 9
# expect dynamic: 25
let base = 4 in
let fun addbase(n) = n + base in
let base = 20 in
addbase(5)
