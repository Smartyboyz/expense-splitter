let inp_image = document.getElementById('inp-upload')
let img_preview = document.getElementById('preview')

inp_image.addEventListener('change', (event) => {

    if(event.target.files && event.target.files[0])

    img_preview.src = URL.createObjectURL(event.target.files[0])
})



