import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { Task, TaskService } from '../../core/services/task.service';

@Component({
  selector: 'app-task-list',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <section class="card grid">
      <h2>Gestión de tareas</h2>

      <form (ngSubmit)="createTask()">
        <div class="form-row">
          <label for="title">Título</label>
          <input id="title" name="title" [(ngModel)]="title" required minlength="3" />
        </div>

        <div class="form-row">
          <label for="description">Descripción</label>
          <textarea id="description" name="description" [(ngModel)]="description"></textarea>
        </div>

        <button type="submit">Guardar en Firebase</button>
      </form>

      <p *ngIf="loading">Cargando...</p>
      <p *ngIf="error">{{ error }}</p>

      <div class="grid">
        <article class="task-item" *ngFor="let task of tasks">
          <div>
            <strong>{{ task.title }}</strong>
            <p>{{ task.description || 'Sin descripción' }}</p>
            <small>Estado: {{ task.completed ? 'Completada' : 'Pendiente' }}</small>
          </div>

          <div class="actions">
            <button class="secondary" type="button" (click)="toggleTask(task)">
              {{ task.completed ? 'Pendiente' : 'Completar' }}
            </button>
            <button class="danger" type="button" (click)="deleteTask(task.id)">Eliminar</button>
          </div>
        </article>
      </div>
    </section>
  `
})
export class TaskListComponent implements OnInit {
  tasks: Task[] = [];
  title = '';
  description = '';
  loading = false;
  error = '';

  constructor(private readonly taskService: TaskService) {}

  ngOnInit(): void {
    this.loadTasks();
  }

  loadTasks(): void {
    this.loading = true;
    this.error = '';

    this.taskService.list().subscribe({
      next: (tasks) => {
        this.tasks = tasks;
        this.loading = false;
      },
      error: () => {
        this.error = 'No se pudo conectar con el backend.';
        this.loading = false;
      }
    });
  }

  createTask(): void {
    if (this.title.trim().length < 3) return;

    this.taskService.create({
      title: this.title.trim(),
      description: this.description.trim() || null,
      completed: false
    }).subscribe({
      next: () => {
        this.title = '';
        this.description = '';
        this.loadTasks();
      },
      error: () => this.error = 'No se pudo guardar la tarea.'
    });
  }

  toggleTask(task: Task): void {
    this.taskService.update(task.id, { completed: !task.completed }).subscribe({
      next: () => this.loadTasks(),
      error: () => this.error = 'No se pudo actualizar la tarea.'
    });
  }

  deleteTask(id: string): void {
    this.taskService.delete(id).subscribe({
      next: () => this.loadTasks(),
      error: () => this.error = 'No se pudo eliminar la tarea.'
    });
  }
}
