const API_BASE = "http://127.0.0.1:8000/api"

let revenueData = []
let revenueChart
let customersData = []

async function loadRevenue(){

const res = await fetch(API_BASE + "/revenue")
revenueData = await res.json()
drawRevenueChart(revenueData)
}
function drawRevenueChart(data){

const labels = data.map(item => item.order_year_month)
const values = data.map(item => item.total_revenue)

const ctx = document.getElementById("revenueChart")

if(revenueChart){
revenueChart.destroy()
}

revenueChart = new Chart(ctx,{
type:"line",
data:{
labels:labels,
datasets:[{
label:"Monthly Revenue",
data:values
}]
}
})

}
function filterRevenue(){

const startMonth = document.getElementById("startMonth").value
const endYear = document.getElementById("endYear").value

const filtered = revenueData.filter(item => {

const orderMonth = item.order_year_month
const orderYear = orderMonth.split("-")[0]

if(startMonth && orderMonth < startMonth) return false
if(endYear && orderYear > endYear) return false

return true

})

drawRevenueChart(filtered)

}

async function loadCategories(){

const res = await fetch(API_BASE + "/categories")
const data = await res.json()

const labels = data.map(item => item.category)
const values = data.map(item => item.total_revenue)

const ctx = document.getElementById("categoryChart")

new Chart(ctx,{
type:"bar",
data:{
labels:labels,
datasets:[{
label:"Revenue by Category",
data:values
}]
}
})
}

async function loadRegions(){

const res = await fetch(API_BASE + "/regions")
const data = await res.json()

const labels = data.map(item => item.region)
const values = data.map(item => item.total_revenue)

const ctx = document.getElementById("regionChart")

new Chart(ctx,{
type:"bar",
data:{
labels:labels,
datasets:[{
label:"Revenue by Region",
data:values
}]
}
})
}

async function loadCustomers(){

const res = await fetch(API_BASE + "/top-customers")
customersData = await res.json()

renderCustomers(customersData)

}
function renderCustomers(data){

const table = document.querySelector("#customersTable tbody")
table.innerHTML = ""

data.forEach(c => {

const row = document.createElement("tr")

row.innerHTML = `
<td>${c.name}</td>
<td>${c.region}</td>
<td>${c.total_spend}</td>
<td>${c.churned}</td>
`

table.appendChild(row)

})

}
function searchCustomer(){

const keyword = document.getElementById("searchBox").value.toLowerCase()

const filtered = customersData.filter(c =>
c.name.toLowerCase().includes(keyword) ||
c.region.toLowerCase().includes(keyword)
)

renderCustomers(filtered)

}
function populateYearFilter(){

const endSelect = document.getElementById("endYear")

const currentYear = new Date().getFullYear()

for(let i = 0; i < 5; i++){

let year = currentYear - i

let option = document.createElement("option")
option.value = year
option.text = year

endSelect.appendChild(option)

}

}
loadRevenue()
loadCategories()
loadRegions()
loadCustomers()
populateYearFilter()
