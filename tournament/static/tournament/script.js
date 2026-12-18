console.log('js подключен')
console.log(document)

const title = document.querySelector('h1')
const register = document.querySelector('#register')
const card = document.querySelector('.card')
const statusRegister = document.querySelector('#status-register')
const prizes = document.querySelector('#prizes')
const toggleButton = document.querySelector('#toggle-prizes')
const sections = document.querySelectorAll('main section')
const preview = document.querySelector('#preview')
const nameInput = document.querySelector('#name')
const nicknameInput = document.querySelector('#nickname')
const equipmentCount = document.querySelector('#equipment-count')
const equipmentInputs = document.querySelectorAll('input[name="equipment"]')

console.log(sections)

// for (const section of sections) {
// 	console.log(section.id)
// }

sections.forEach(section => {
	console.log(section.id)
})


statusRegister.innerHTML = '<strong>Осталось мало мест</strong>'

// register.classList.add('highlight')
// register.classList.remove('highlight')
register.classList.toggle('highlight')

prizes.hidden = true
prizes.hidden = false

toggleButton.addEventListener('click', () => {
	prizes.hidden = !prizes.hidden
	toggleButton.textContent = prizes.hidden ? 'Показать призы' : 'Скрыть призы'
})

function updatePreview() {
	const name = nameInput.value.trim()
	const nickname = nicknameInput.value.trim()

	if (name === '' || nickname === '') {
		preview.textContent = 'Заполните имя и ник'
	} else {
		preview.textContent = `Участник: ${name}, ник: ${nickname}.`
	}
}

nameInput.addEventListener('input', updatePreview)
nicknameInput.addEventListener('input', updatePreview)

function updateEquipmentCount() {
	const selected = document.querySelectorAll('input[name="equipment"]:checked')

	equipmentCount.textContent = `Выбрано оборудования: ${selected.length()}`
}

equipmentInputs.forEach(input => {
	input.addEventListener('change', updateEquipmentCount)
})
