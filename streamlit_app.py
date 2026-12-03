
<!DOCTYPE html>
<html>
<head>
    <title>Addition Calculator</title>
</head>
<body>

    <h2>Addition Calculator</h2>

    <input type="number" id="a" placeholder="First Number">
    +
    <input type="number" id="b" placeholder="Second Number">

    <button onclick="add()">Add</button>

    <h3 id="result">Result: </h3>

    <script>
        function add() {
            let a = Number(document.getElementById("a").value);
            let b = Number(document.getElementById("b").value);

            document.getElementById("result").innerHTML =
                "Result: " + (a + b);
        }
    </script>

</body>
</html>
