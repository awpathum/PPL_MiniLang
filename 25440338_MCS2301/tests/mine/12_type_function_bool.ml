# Boolean argument to int function type error
# expect ast: (fun f x (* x 2) (call f true))
# expect check: TYPE ERROR
let fun f(x) = x * 2 in
f(true)
