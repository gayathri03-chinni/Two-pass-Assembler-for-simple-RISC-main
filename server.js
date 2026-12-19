const express = require("express");
const fileUpload = require("express-fileupload");
const cors = require("cors");
const { exec } = require("child_process");
const path = require("path");
const fs = require("fs");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(fileUpload());

// serve all files in this folder (including index.html)
app.use(express.static(__dirname));

app.post("/upload", (req, res) => {

    if (!req.files || !req.files.assembly) {
        return res.status(400).send("No file uploaded.");
    }

    const inputFile = path.join(__dirname, "input.asm");
    const hexFile = path.join(__dirname, "output.hex");

    req.files.assembly.mv(inputFile, (err) => {

        if (err) {
            console.error(err);
            return res.status(500).send("File save error");
        }

        exec("assembler.exe input.asm output.bin", (error) => {

            if (error) {
                console.error(error);
                return res.status(500).send("Assembler execution failed");
            }

            // ✅ ONLY READ HEX FILE
            fs.readFile(hexFile, "utf8", (err, hexData) => {

                if (err) {
                    console.error(err);
                    return res.status(500).send("Error reading hex file");
                }

                // ✅ SEND ONLY HEX
                res.json({
                    hex: hexData
                });

            });

        });

    });

});
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}`);
});