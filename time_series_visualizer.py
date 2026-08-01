import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import datetime

def draw_line_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    
    # Limpiar datos (filtrar top/bottom 2.5%)
    df_clean = df[(df['value'] >= df['value'].quantile(0.025)) & 
                  (df['value'] <= df['value'].quantile(0.975))]
    
    # Crear gráfico de líneas
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df_clean.index, df_clean['value'])
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    plt.tight_layout()
    plt.savefig('line_plot.png')
    plt.close()
    
    return fig

def draw_bar_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    df_clean = df[(df['value'] >= df['value'].quantile(0.025)) & 
                  (df['value'] <= df['value'].quantile(0.975))]
    
    # Agrupar por año y mes
    df_bar = df_clean.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    
    # Calcular promedios
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Crear gráfico de barras
    fig, ax = plt.subplots(figsize=(12, 6))
    df_bar.plot(kind='bar', ax=ax, legend=True)
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months', labels=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    
    plt.tight_layout()
    plt.savefig('bar_plot.png')
    plt.close()
    
    return fig

def draw_box_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    df_clean = df[(df['value'] >= df['value'].quantile(0.025)) & 
                  (df['value'] <= df['value'].quantile(0.975))]
    
    # Preparar datos para box plots
    df_box = df_clean.copy()
    df_box['year'] = df_box.index.year
    df_box['month'] = df_box.index.strftime('%b')
    
    # Crear dos gráficos de caja
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Box plot por año
    sns.boxplot(x='year', y='value', data=df_box, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    
    # Box plot por mes
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month', y='value', data=df_box, ax=ax2, order=month_order)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    
    plt.tight_layout()
    plt.savefig('box_plot.png')
    plt.close()
    
    return fig

# NO MODIFICAR
if __name__ == "__main__":
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()