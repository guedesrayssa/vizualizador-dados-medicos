# This entrypoint file to be used in development. Start by reading README.md
import medical_data_visualizer

# Test your function by calling it here
print("Gerando gráfico categórico...")
medical_data_visualizer.draw_cat_plot()
print("Gráfico categórico salvo como 'catplot.png'")

print("Gerando mapa de calor...")
medical_data_visualizer.draw_heat_map()
print("Mapa de calor salvo como 'heatmap.png'")

print("Visualizações geradas com sucesso!")