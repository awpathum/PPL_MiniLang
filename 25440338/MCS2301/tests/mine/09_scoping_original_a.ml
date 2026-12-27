# Original static/dynamic scoping test A
# expect ast: (let x 2 (fun f n (+ n x) (let x 100 (+ (call f 3) x))))
# expect check: OK
# expect static: 105
# expect dynamic: 203
let x = 2 in
let fun f(n) = n + x in
let x = 100 in
f(3) + x
