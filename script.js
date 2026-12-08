let images = [
    "3.jpg",
    "4.jpg",
    "2.jpg"
];

let index = 0;

let slide = document.getElementById("slide");

let prev = document.getElementById("prev");

let next = document.getElementById("next");

let dots = document.querySelectorAll(".dot");

function updateDots() {

    dots.forEach(function(dot, i) {

        dot.classList.toggle("active", i === index);

    });

}


next.addEventListener("click", function() {

    index++;

    if (index >= images.length) {
        index = 0;
    }

    slide.src = images[index];

    updateDots();

});

prev.addEventListener("click", function() {

    index--;

    if (index < 0) {
        index = images.length - 1;
    }

    slide.src = images[index];

    updateDots();

});


dots.forEach(function(dot, i) {

    dot.addEventListener("click", function() {

        index = i;

        slide.src = images[index];

        updateDots();

    });

});