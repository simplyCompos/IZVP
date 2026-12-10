using System;
using System.Drawing;
using System.Windows.Forms;
namespace ShoppingCart
{
    public partial class Form1 : Form
    {
        private ListBox listBoxItems;
        private Label labelTotal;
        private CheckBox checkBoxVat;
        private (string Name, decimal Price, int Quantity)[] items =
        {
            ("Книга", 250m, 2),
            ("Ручка", 30m, 3)
        };
        public Form1()
        {
            InitializeComponent();
            CreateInterface();
            UpdateCart();
        }
        private void CreateInterface()
        {
            Text = "Перевірка кошика";
            Size = new Size(450, 350);
            StartPosition = FormStartPosition.CenterScreen;
            listBoxItems = new ListBox();
            listBoxItems.Location = new Point(20, 20);
            listBoxItems.Size = new Size(390, 150);
            labelTotal = new Label();
            labelTotal.Location = new Point(20, 190);
            labelTotal.Size = new Size(390, 30);
            labelTotal.Font = new Font("Arial", 12);
            checkBoxVat = new CheckBox();
            checkBoxVat.Text = "ПДВ 20%";
            checkBoxVat.Location = new Point(20, 235);
            checkBoxVat.AutoSize = true;
            checkBoxVat.CheckedChanged += (s, e) =>
                UpdateCart();
            Controls.Add(listBoxItems);
            Controls.Add(labelTotal);
            Controls.Add(checkBoxVat);
        }
        private void UpdateCart()
        {
            listBoxItems.Items.Clear();
            decimal total = 0;
            foreach (var item in items)
            {
                decimal cost = item.Price * item.Quantity;
                total += cost;
                listBoxItems.Items.Add(
                    $"{item.Name} | Кількість: {item.Quantity} | Вартість: {cost:0.00} грн"
                );
            }
            if (checkBoxVat.Checked)
            {
                total *= 1.20m;
            }
            labelTotal.Text = $"Загальна вартість: {total:0.00} грн";
        }
    }
}
