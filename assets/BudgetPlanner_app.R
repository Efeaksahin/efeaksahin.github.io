#
# This is a Shiny web application. You can run the application by clicking
# the 'Run App' button above.
#
# Find out more about building applications with Shiny here:
#
#    https://shiny.posit.co/
#

library(shiny)
library(DT)

budget_elements <- function() {
  data.frame(
    Category = c("Time Frame","Rent", "Monthly Expenses", "Tuition Fee", "Extras","Total"),
    Requested = c(0,0,0,0,0,0),
    Sent = c(0,0,0,0,0,0),
    stringsAsFactors = FALSE
  )
}

ui <- fluidPage(
  titlePanel("Budget Planner"),
  sidebarLayout(
    sidebarPanel(
      textInput("new_name", "Add a person", placeholder = "e.g. Zeynep"),
      actionButton("add_person","add"),
      hr(),
     uiOutput("person_picker")
    ),
  mainPanel(
    p("this app is running")
    )
  )
)


server <- function(input, output, session) {
  output$person_picker <- renderUI({
    helpText("Person picker will appear here")
  })
}
shinyApp(ui, server)
