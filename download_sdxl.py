from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="stabilityai/stable-diffusion-xl-base-1.0",
    local_dir="/home/mspit_spce/AI/models/sdxl-base",
    local_dir_use_symlinks=False,
)
