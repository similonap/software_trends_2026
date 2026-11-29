(module
  (import "math" "callback" (func $callback (param i32)))
  (export "add" (func $add))
  (func $add (param $a i32) (param $b i32) (result i32)
    (local $sum i32)
    local.get $a
    local.get $b
    i32.add
    local.set $sum
    local.get $sum
    call $callback   ;; roept de JavaScript-functie aan met $sum
    local.get $sum)  ;; geeft $sum terug

  ;; Bonus: vermenigvuldigen
  (export "maal" (func $maal))
  (func $maal (param $a i32) (param $b i32) (result i32)
    local.get $a
    local.get $b
    i32.mul))
